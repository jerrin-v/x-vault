# Jerrin Varghese — X Vault (passwords, bookmarks and history)

Website: **https://jerrin-v.github.io/x-vault/** (test build, sample data)

Android app: **[download the newest version](https://github.com/jerrin-v/x-vault/releases/latest/download/X-Vault.apk)**. Later versions install from inside the app.

X Vault keeps passwords, bookmarks and browsing history from every browser in one place, locked with the
owner's own key. It is being built as a browser extension, a mobile app and a web portal.

## Latest updates

The last 3 updates of each, pushed here, newest first.

### Website

<!-- latest-updates:start -->
| Updated | Change | Version | Commit |
| --- | --- | --- | --- |
| Sun 27 Dec 2026, 10:52:39 PM UAE<br><sub>Sun 27 Dec 2026, 6:52:39 PM UTC</sub> | Folder on the first tab when adding a password, folder trees in every dropdown, clearer reminder titles | v1.1.70 | [`1259289`](https://github.com/jerrin-v/x-vault/commit/125928923f04f2b73d9cd056e8e336e5cb9b837b) |
| Sun 27 Dec 2026, 6:02:06 PM UAE<br><sub>Sun 27 Dec 2026, 2:02:06 PM UTC</sub> | New Cards page, sorting on every table column, one height for buttons and fields | v1.1.68 | [`b67e32f`](https://github.com/jerrin-v/x-vault/commit/b67e32f4094dc830faf7d8e7f8513351e538df48) |
| Sat 26 Dec 2026, 12:10:02 PM UAE<br><sub>Sat 26 Dec 2026, 8:10:02 AM UTC</sub> | Newest visits come in at the top of History, commas in long numbers, long bookmark lists open at once on a phone | v1.1.60 | [`5a1eed8`](https://github.com/jerrin-v/x-vault/commit/5a1eed8275fc4a99f18bd88b39d9fa9f052824f2) |
<!-- latest-updates:end -->

### Plugin (browser extension)

<!-- plugin-updates:start -->
| Updated | Change | Version | Commit |
| --- | --- | --- | --- |
| Sun 27 Dec 2026, 10:52:39 PM UAE<br><sub>Sun 27 Dec 2026, 6:52:39 PM UTC</sub> | Save box works on pages that rebuild themselves, Folder on the first tab when adding a password | v1.0.69 | [`1259289`](https://github.com/jerrin-v/x-vault/commit/125928923f04f2b73d9cd056e8e336e5cb9b837b) |
| Sun 27 Dec 2026, 6:02:06 PM UAE<br><sub>Sun 27 Dec 2026, 2:02:06 PM UTC</sub> | New Cards page, one height for buttons and fields, popups no longer close from outside clicks | v1.0.68 | [`b67e32f`](https://github.com/jerrin-v/x-vault/commit/b67e32f4094dc830faf7d8e7f8513351e538df48) |
| Sat 26 Dec 2026, 12:10:02 PM UAE<br><sub>Sat 26 Dec 2026, 8:10:02 AM UTC</sub> | Newest visits at the top, commas in long numbers, bigger key button in low fields | v1.0.61 | [`5a1eed8`](https://github.com/jerrin-v/x-vault/commit/5a1eed8275fc4a99f18bd88b39d9fa9f052824f2) |
<!-- plugin-updates:end -->

## Update it

1. **Ask Claude for the change.** The version goes up by 1 in the last place (v1.1.0 → v1.1.1 → …).
2. **Say "Push".** Nothing is pushed here before that.
3. The update shows in the tables above.

## What's in this repo

- `backup/` — the website, the Android app and the plugin, sealed with [age](https://age-encryption.org), and the website version it holds.
- `keys/backup-recipient.txt` — the public key the backup is sealed with.
- `tools/` — seals a new version and keeps the tables above up to date.
- `.github/workflows/` — publish the website, build the Android app and update the tables after every push.

**To open the backup, see [RESTORE.md](RESTORE.md).**

Note: no passwords, bookmarks or history are kept in this repo.

---

© 2026 Jerrin Varghese. All rights reserved — see [LICENSE](LICENSE).
