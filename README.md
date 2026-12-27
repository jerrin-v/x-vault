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
| Sun 27 Dec 2026, 6:02:06 PM UAE<br><sub>Sun 27 Dec 2026, 2:02:06 PM UTC</sub> | New Cards page, sorting on every table column, one height for buttons and fields | v1.1.68 | [`b67e32f`](https://github.com/jerrin-v/x-vault/commit/b67e32f4094dc830faf7d8e7f8513351e538df48) |
| Sat 26 Dec 2026, 12:10:02 PM UAE<br><sub>Sat 26 Dec 2026, 8:10:02 AM UTC</sub> | Newest visits come in at the top of History, commas in long numbers, long bookmark lists open at once on a phone | v1.1.60 | [`5a1eed8`](https://github.com/jerrin-v/x-vault/commit/5a1eed8275fc4a99f18bd88b39d9fa9f052824f2) |
| Sat 26 Dec 2026, 10:22:14 AM UAE<br><sub>Sat 26 Dec 2026, 6:22:14 AM UTC</sub> | Loading card with each step while your vault opens | v1.1.58 | [`3716f19`](https://github.com/jerrin-v/x-vault/commit/3716f19d9ffb0cefb45896ded88db10a64f742c7) |
<!-- latest-updates:end -->

### Plugin (browser extension)

<!-- plugin-updates:start -->
| Updated | Change | Version | Commit |
| --- | --- | --- | --- |
| Sun 27 Dec 2026, 6:02:06 PM UAE<br><sub>Sun 27 Dec 2026, 2:02:06 PM UTC</sub> | New Cards page, one height for buttons and fields, popups no longer close from outside clicks | v1.0.68 | [`b67e32f`](https://github.com/jerrin-v/x-vault/commit/b67e32f4094dc830faf7d8e7f8513351e538df48) |
| Sat 26 Dec 2026, 12:10:02 PM UAE<br><sub>Sat 26 Dec 2026, 8:10:02 AM UTC</sub> | Newest visits at the top, commas in long numbers, bigger key button in low fields | v1.0.61 | [`5a1eed8`](https://github.com/jerrin-v/x-vault/commit/5a1eed8275fc4a99f18bd88b39d9fa9f052824f2) |
| Sat 26 Dec 2026, 1:35:23 AM UAE<br><sub>Fri 25 Dec 2026, 9:35:23 PM UTC</sub> | Sign out is now in Profile, as on the website | v1.0.59 | [`333e59f`](https://github.com/jerrin-v/x-vault/commit/333e59f2947c9b4076bdc618adba4b7e09ba9ff8) |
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
