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
| Fri 01 Jan 2027, 8:49:52 PM UAE<br><sub>Fri 01 Jan 2027, 4:49:52 PM UTC</sub> | sign-in and PIN fields easy to see on a computer, Settings always opens at Profile | v1.1.84 | [`4c79655`](https://github.com/jerrin-v/x-vault/commit/4c79655a4afdbfab21cbf8f33152872604df4333) |
| Tue 29 Dec 2026, 5:06:34 PM UAE<br><sub>Tue 29 Dec 2026, 1:06:34 PM UTC</sub> | scroll bars stay inside the rounded corners | v1.1.83 | [`71fe740`](https://github.com/jerrin-v/x-vault/commit/71fe74026044b322225f9673c6cca8f94723cf32) |
| Mon 28 Dec 2026, 4:36:34 PM UAE<br><sub>Mon 28 Dec 2026, 12:36:34 PM UTC</sub> | No outline on History tabs, the whole top menu fits, revoked devices in grey | v1.1.82 | [`0f6c26a`](https://github.com/jerrin-v/x-vault/commit/0f6c26a3e2f27d686b14349c3854317012f4d5e3) |
<!-- latest-updates:end -->

### Plugin (browser extension)

<!-- plugin-updates:start -->
| Updated | Change | Version | Commit |
| --- | --- | --- | --- |
| Fri 01 Jan 2027, 1:07:00 PM UAE<br><sub>Fri 01 Jan 2027, 9:07:00 AM UTC</sub> | clear messages when there is no connection | v1.0.76 | [`902d326`](https://github.com/jerrin-v/x-vault/commit/902d326ab9469532a1c887eed11868676594db03) |
| Tue 29 Dec 2026, 5:06:34 PM UAE<br><sub>Tue 29 Dec 2026, 1:06:34 PM UTC</sub> | scroll bars stay inside the rounded corners | v1.0.75 | [`71fe740`](https://github.com/jerrin-v/x-vault/commit/71fe74026044b322225f9673c6cca8f94723cf32) |
| Mon 28 Dec 2026, 4:36:34 PM UAE<br><sub>Mon 28 Dec 2026, 12:36:34 PM UTC</sub> | Tabs answer to the mouse and fit in a narrow window | v1.0.74 | [`0f6c26a`](https://github.com/jerrin-v/x-vault/commit/0f6c26a3e2f27d686b14349c3854317012f4d5e3) |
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
