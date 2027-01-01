# X Vault (jerrin-v/x-vault) — notes for Claude

Jerrin's keeper for passwords, bookmarks and history. This public repo holds the app **only sealed**, like his
other repos: `backup/x-vault.tar.gz.age` is the whole app folder, sealed with age to
`keys/backup-recipient.txt`. Everything about how the app works, and its version history, is in the notes
inside that sealed folder (`CLAUDE.md` and `REPO-NOTES.md`). Keep this public file short: no app details,
no storage or sign-in details, no secret names, no personal details.

## Working on X Vault
1. The private key is Jerrin's, kept on his Mac outside the repo. Never print it, commit it, copy it into a
   chat workspace or keep it after the work. Without it, the source of truth for the page is the claude.ai
   artifact "X Vault".
2. Open the backup outside the repo:
   `mkdir -p /home/claude/x-vault-src && age -d -i <key file> backup/x-vault.tar.gz.age | tar -xz -C /home/claude/x-vault-src`.
   Read its `CLAUDE.md` and `REPO-NOTES.md` before changing anything.
3. Change and test there (`npm test`), then seal: `sh tools/pack.sh /home/claude/x-vault-src` (public key only).
4. Write version notes in the sealed folder's `CLAUDE.md` and `REPO-NOTES.md`, never here.

## Rules
- Push to GitHub only when Jerrin's message says "Push" ("Push it", "Let's push" count).
- Every app update raises the version by 1 in the last place; the last place runs to 99, then x.(y+1).0.
- Never commit an opened app file, a key, a password or an .xvt backup. `.gitignore` blocks them.
- README: short, in the style of his other repos, no pictures, no feature details, no security details.
  The two tables (website and plugin) list only versions Jerrin pushed himself.

## When Jerrin says "Push"
One "Push" sends both the website and the plugin, whichever have changes since the last push. Compare both versions
with the README tables first, so neither is left behind.
1. `git pull --rebase origin main`.
2. Seal the new version and commit `backup/` as `vX.Y.Z: what changed`. If the plugin changed too, add a line under it:
   `Plugin vX.Y.Z: what changed`. If only the plugin changed, use that line as the first line.
3. `python3 tools/update-log.py`, then commit `README.md` alone as "README: latest updates".
4. Push both commits to `main`, check the Publish site and Update log runs, then open the website and read the version.
5. The "Android app" run builds, signs, tests and releases the app of the same version by itself. Check that it ends well and that
   Releases has `vX.Y.Z` with `X-Vault.apk`. A change to the app alone also raises the website version. Never replace or delete
   `keys/android-signing.age` or `keys/android-cert.txt`: with another key, phones can no longer update.
6. If the plugin changed, also put it in the plugin folder on the Mac this chat is linked to, without waiting for "Pull" (his rule, 1 Jan 2027).
   Move the old one to `Archive` first, compare the files, and tell him to reload it. The folders are in the sealed notes. Say so if no Mac is reachable.

## When Jerrin says "Pull"
Puts the newest pushed plugin (never the website) into the Mac folder he names, on the Mac he is using.
1. He gives two paths each time: the private key file and the target folder. Ask for whichever is missing.
2. Do all of it in the shell on that Mac: download `backup/x-vault.tar.gz.age` from `main` to a temporary folder,
   open it there with the key file read in place (`age`, or `pyrage` from pip), and take only `extension/`.
   Use the key only for this step. Never print, copy, stage or keep it, and take nothing else from its folder.
3. If the target already holds a plugin, move that one to `Archive` first. Check the version, then delete the temporary folder.
