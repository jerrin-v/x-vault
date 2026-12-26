# Jerrin Varghese — X Vault (passwords, bookmarks and history)

Website: **https://jerrin-v.github.io/x-vault/** (test build, sample data)

X Vault keeps passwords, bookmarks and browsing history from every browser in one place, locked with the
owner's own key. It is being built as a browser extension, a mobile app and a web portal.

## Latest updates

The last 3 updates of each, pushed here, newest first.

### Website

<!-- latest-updates:start -->
| Updated | Change | Version | Commit |
| --- | --- | --- | --- |
| Sat 26 Dec 2026, 1:35:23 AM UAE<br><sub>Fri 25 Dec 2026, 9:35:23 PM UTC</sub> | Restore defaults is now inside Backup & Restore | v1.1.56 | [`07a7ef7`](https://github.com/jerrin-v/x-vault/commit/07a7ef768a81527b6449e05770cc5c6500f4afe7) |
| Fri 25 Dec 2026, 2:35:20 PM UAE<br><sub>Fri 25 Dec 2026, 10:35:20 AM UTC</sub> | Folder lists on the phone show a tree with lines, open at your folder | v1.1.55 | [`f8c0e87`](https://github.com/jerrin-v/x-vault/commit/f8c0e8755f3ac3aa679584609b6989c4e911d17a) |
| Fri 25 Dec 2026, 2:06:33 PM UAE<br><sub>Fri 25 Dec 2026, 10:06:33 AM UTC</sub> | One slim scrollbar everywhere, inside the rounded corners | v1.1.54 | [`9dbb0ef`](https://github.com/jerrin-v/x-vault/commit/9dbb0ef176e92d727ddd1fa0287dca6c0e81d65d) |
<!-- latest-updates:end -->

### Plugin (browser extension)

<!-- plugin-updates:start -->
| Updated | Change | Version | Commit |
| --- | --- | --- | --- |
| Sat 26 Dec 2026, 1:35:23 AM UAE<br><sub>Fri 25 Dec 2026, 9:35:23 PM UTC</sub> | Sign out is now in Profile, as on the website | v1.0.59 | [`07a7ef7`](https://github.com/jerrin-v/x-vault/commit/07a7ef768a81527b6449e05770cc5c6500f4afe7) |
| Fri 25 Dec 2026, 11:29:12 PM UAE<br><sub>Fri 25 Dec 2026, 7:29:12 PM UTC</sub> | Move window at normal size, one window at a time, logo in line with the buttons | v1.0.58 | [`570ba23`](https://github.com/jerrin-v/x-vault/commit/570ba239817d3e7768952b11d610beffb75de4b3) |
| Fri 25 Dec 2026, 2:35:20 PM UAE<br><sub>Fri 25 Dec 2026, 10:35:20 AM UTC</sub> | Folder lists and List view show a tree with lines, open at your folder | v1.0.55 | [`f8c0e87`](https://github.com/jerrin-v/x-vault/commit/f8c0e8755f3ac3aa679584609b6989c4e911d17a) |
<!-- plugin-updates:end -->

## Update it

1. **Ask Claude for the change.** The version goes up by 1 in the last place (v1.1.0 → v1.1.1 → …).
2. **Say "Push".** Nothing is pushed here before that.
3. The update shows in the tables above.

## What's in this repo

- `backup/` — the website and the plugin, sealed with [age](https://age-encryption.org), and the website version it holds.
- `keys/backup-recipient.txt` — the public key the backup is sealed with.
- `tools/` — seals a new version and keeps the tables above up to date.
- `.github/workflows/` — publish the website and update the tables after every push.

**To open the backup, see [RESTORE.md](RESTORE.md).**

Note: no passwords, bookmarks or history are kept in this repo.

---

© 2026 Jerrin Varghese. All rights reserved — see [LICENSE](LICENSE).
