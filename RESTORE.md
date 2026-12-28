# Restore X Vault from this backup

The app and its source are in `backup/x-vault.tar.gz.age`, sealed with [age](https://age-encryption.org).
To open it you need the private key (kept outside this repo). Install age first: `brew install age` on a Mac,
`apt-get install age` on Linux.

## 1. Open it on a computer

```sh
mkdir x-vault-src
age -d -i /path/to/X-Vault-private-key.txt backup/x-vault.tar.gz.age | tar -xz -C x-vault-src
```

`x-vault-src/index.html` is the page exactly as on claude.ai. Never commit the opened files back into this repo.

## 2. Publish it as a website again

The **Publish site** workflow (`.github/workflows/publish.yml`) opens the backup with the `SITE_BACKUP_KEY`
secret and puts its `index.html` on GitHub Pages after every push to main, at
`https://jerrin-v.github.io/x-vault/`. A new repo or account needs that repository secret first, and one
setting, made once: **Settings → Pages → Build and deployment → Source: GitHub Actions**. Then
**Actions → Publish site → Run workflow**.

## 3. Rebuild the live app

Publish `index.html` as a new claude.ai artifact (no capabilities needed).

## 4. Change it and seal it again

Open the backup (step 1) in a folder outside this repo, add a change under `src/`, rebuild with
`python3 src/build.py`, run `npm test`, then seal the folder into `backup/` and push:

```sh
sh tools/pack.sh /path/to/x-vault-src
```

Sealing needs only the public key in `keys/backup-recipient.txt`.

## 5. The Android app

`android/` in the opened backup is the app's project. The **Android app** workflow builds it and adds it to Releases. Its signing
key is `keys/android-signing.age`, sealed like the backup and opened with the same private key. Keep that file: an app signed
with another key can't update the one on a phone.

## Lost the key?

The backup can't be opened without it, so keep a copy of the key file. With a readable copy of the app folder
still at hand, make a new key pair, replace `keys/backup-recipient.txt` and seal the folder again.
