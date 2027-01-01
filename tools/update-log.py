#!/usr/bin/env python3
"""Rewrites the "Latest updates" table in README.md from this repo's history.

Run by the Update log workflow after every push to main; it can also be run by hand. The table lists
the newest 3 updates on main: when each was made (UAE time and UTC), what changed (the first line of
the commit, without its "v1.0.1: " prefix), the app version at that commit (from backup/BUILD.txt) and the
commit. The commits that only save this table, README or tool fixes (no new backup/x-vault.tar.gz.age) and the
hourly job-list refreshes ("data: ..."), are left out:
the table lists only the versions Jerrin pushed himself. Running it twice changes nothing.

The second table lists the plugin (the browser extension) in the same way. A push that carries a new plugin
says so in its commit: a line "Plugin v1.0.20: what changed" under the first line or, when only the plugin
changed, as the first line itself.

    python3 tools/update-log.py            the history up to HEAD
    python3 tools/update-log.py origin/main
"""
import datetime, os, re, subprocess, sys

KEEP = 3
START, END = '<!-- latest-updates:start -->', '<!-- latest-updates:end -->'
P_START, P_END = '<!-- plugin-updates:start -->', '<!-- plugin-updates:end -->'
LOG_SUBJECT = 'README: latest updates'
DATA_SUBJECT = 'data:'  # the hourly job-list refresh: never a version, never in the table
UAE = datetime.timezone(datetime.timedelta(hours=4), 'UAE')
REPO = os.environ.get('GITHUB_REPOSITORY', 'jerrin-v/x-vault')
root = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..')
readme = os.path.join(root, 'README.md')
ref = sys.argv[1] if len(sys.argv) > 1 else 'HEAD'

git = lambda *a: subprocess.check_output(['git', '-C', root, *a], text=True, stderr=subprocess.DEVNULL).strip()


def renumber(v):  # 29 Nov 2026: the last place runs 0-99, so v1.0.100-v1.0.116 are shown as v1.1.0-v1.1.16
    m = re.fullmatch(r'v(\d+)\.(\d+)\.(\d+)', v)
    if not m: return v
    a, b, c = map(int, m.groups())
    return f'v{a}.{b + c // 100}.{c % 100}'


PLUGIN = re.compile(r'^Plugin (v\d+(?:\.\d+)+): *(.+)$', re.M | re.I)
PLUGIN_BEFORE = {  # pushes made before commits had a "Plugin" line
    '06455c4': ('v1.0.19', 'history in groups by day, week, month and year; new headings, hover and padding'),
    '1189576': ('v1.0.11', 'the “Never for this site” list can be changed in Settings'),
    '7189f21': ('v1.0.10', 'phone-size design, dot menu, bigger view over the page'),
}
RELABEL = {}  # commit -> version label, if a build is ever pushed under a wrong label


def version_at(sha):  # the backup's BUILD.txt ("app: X Vault v1.0.1 · packed ...")
    try:
        m = re.search(r'X Vault (v\d+(?:\.\d+)+)', git('show', f'{sha}:backup/BUILD.txt'))
        if sha[:7] in RELABEL: return RELABEL[sha[:7]]
        if m: return renumber(m.group(1))
    except subprocess.CalledProcessError: pass
    return ''


DAYS, MONTHS = 'Mon Tue Wed Thu Fri Sat Sun'.split(), 'Jan Feb Mar Apr May Jun Jul Aug Sep Oct Nov Dec'.split()


def fmt(d):  # Sat 14 Nov 2026, 9:05:07 AM
    return f'{DAYS[d.weekday()]} {d.day:02d} {MONTHS[d.month - 1]} {d.year}, {(d.hour + 11) % 12 + 1}:{d.minute:02d}:{d.second:02d} {"AM" if d.hour < 12 else "PM"}'


rows, prows = [], []
for line in git('log', '--first-parent', '-n', '60', '--format=%H%x09%cI%x09%s', ref).splitlines():
    sha, when, subject = line.split('\t', 2)
    if subject.startswith(LOG_SUBJECT) or subject.startswith(DATA_SUBJECT) or subject.lower().startswith("notes:"): continue
    # 12 Dec 2026: only pushes that carry a new sealed app are versions; README or tool fixes are left out
    if 'backup/x-vault.tar.gz.age' not in git('diff-tree', '--root', '--no-commit-id', '--name-only', '-r', sha).split('\n'): continue
    when = datetime.datetime.fromisoformat(when)
    cell = lambda change, ver: (f'| {fmt(when.astimezone(UAE))} UAE<br><sub>{fmt(when.astimezone(datetime.timezone.utc))} UTC</sub> '
                                f'| {change} | {ver} | [`{sha[:7]}`](https://github.com/{REPO}/commit/{sha}) |')
    m = PLUGIN.search(git('log', '-1', '--format=%B', sha))
    plug = m.groups() if m else PLUGIN_BEFORE.get(sha[:7])
    if plug and len(prows) < KEEP: prows.append(cell(plug[1].strip().replace('|', '\\|'), plug[0]))
    if len(rows) < KEEP and not PLUGIN.match(subject):
        change = re.sub(r'^v\d+(?:\.\d+)+: *', '', subject).replace('|', '\\|')
        change = re.sub(r'; extension v[\d.]+ in the sealed source$', '', change)  # the plugin has its own table
        rows.append(cell(change, version_at(sha)))
    if len(rows) == KEEP and len(prows) == KEEP: break
EARLIER = os.path.join(root, 'tools', 'earlier-updates.md')
if len(rows) < KEEP and os.path.exists(EARLIER):
    rows += [l.strip() for l in open(EARLIER, encoding='utf-8') if l.startswith('| ')][:KEEP - len(rows)]
head = ['| Updated | Change | Version | Commit |', '| --- | --- | --- | --- |']

text = open(readme, encoding='utf-8').read()
if text.count(START) != 1 or text.count(END) != 1:
    print('README.md has no latest-updates markers; nothing to do.'); sys.exit(0)
before, rest = text.split(START, 1)
block, after = rest.split(END, 1)
new = before + START + '\n' + '\n'.join(head + rows) + '\n' + END + after
if new.count(P_START) == 1 and new.count(P_END) == 1:
    before, rest = new.split(P_START, 1)
    new = before + P_START + '\n' + '\n'.join(head + prows) + '\n' + P_END + rest.split(P_END, 1)[1]
if new == text:
    print('Latest updates already up to date.'); sys.exit(0)
open(readme, 'w', encoding='utf-8').write(new)
print(f'Listed {len(rows)} update(s), newest:', rows[0].split(' | ')[1] if rows else 'none')
