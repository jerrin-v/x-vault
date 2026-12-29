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
| Tue 29 Dec 2026, 5:06:34 PM UAE<br><sub>Tue 29 Dec 2026, 1:06:34 PM UTC</sub> | scroll bars stay inside the rounded corners | v1.1.83 | [`71fe740`](https://github.com/jerrin-v/x-vault/commit/71fe74026044b322225f9673c6cca8f94723cf32) |
| Mon 28 Dec 2026, 4:36:34 PM UAE<br><sub>Mon 28 Dec 2026, 12:36:34 PM UTC</sub> | No outline on History tabs, the whole top menu fits, revoked devices in grey | v1.1.82 | [`0f6c26a`](https://github.com/jerrin-v/x-vault/commit/0f6c26a3e2f27d686b14349c3854317012f4d5e3) |
| Mon 28 Dec 2026, 3:15:38 PM UAE<br><sub>Mon 28 Dec 2026, 11:15:38 AM UTC</sub> | A password page before the website and the Android app | v1.1.79 | [`e5677e8`](https://github.com/jerrin-v/x-vault/commit/e5677e873e3a974214a51ae806bbf64b3eb7b41b) |
<!-- latest-updates:end -->

### Plugin (browser extension)

<!-- plugin-updates:start -->
| Updated | Change | Version | Commit |
| --- | --- | --- | --- |
| Tue 29 Dec 2026, 5:06:34 PM UAE<br><sub>Tue 29 Dec 2026, 1:06:34 PM UTC</sub> | scroll bars stay inside the rounded corners | v1.0.75 | [`71fe740`](https://github.com/jerrin-v/x-vault/commit/71fe74026044b322225f9673c6cca8f94723cf32) |
| Mon 28 Dec 2026, 4:36:34 PM UAE<br><sub>Mon 28 Dec 2026, 12:36:34 PM UTC</sub> | Tabs answer to the mouse and fit in a narrow window | v1.0.74 | [`0f6c26a`](https://github.com/jerrin-v/x-vault/commit/0f6c26a3e2f27d686b14349c3854317012f4d5e3) |
| Mon 28 Dec 2026, 2:41:07 PM UAE<br><sub>Mon 28 Dec 2026, 10:41:07 AM UTC</sub> | a deeper orange on the Need attention card | v1.0.73 | [`566a528`](https://github.com/jerrin-v/x-vault/commit/566a528f1d6794bcf6776f3948173b07b7a8f2dc) |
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
