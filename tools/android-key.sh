#!/bin/sh
# The Android app's signing key. Android installs an update over the old version only when both are signed with the same key,
# so this key is made once and never changed. It is kept here only sealed (keys/android-signing.age), with the same public
# key as the backup; keys/android-cert.txt is its public fingerprint.
#
#   sh tools/android-key.sh make                        makes and seals it (the Android app workflow does this, once)
#   sh tools/android-key.sh sign <private key file> <unsigned.apk> <signed.apk>
#
# Nothing secret is printed, and the opened key is removed again at the end.
set -eu
umask 077
cd "$(dirname "$0")/.."
sealed=keys/android-signing.age; cert=keys/android-cert.txt
t=$(mktemp -d); trap 'rm -rf "$t"' EXIT INT TERM
case "${1:-}" in
make)
  if [ -e "$sealed" ] || [ -e "$cert" ]; then echo "The signing key exists already. It is never replaced." >&2; exit 1; fi
  openssl rand -hex 32 | tr -d '\n' > "$t/pw"
  keytool -genkeypair -keystore "$t/key.p12" -storetype PKCS12 -storepass:file "$t/pw" -alias xvault -keyalg RSA -keysize 4096 \
    -sigalg SHA256withRSA -validity 36500 -dname "CN=X Vault, O=Jerrin Varghese, C=AE" >/dev/null 2>&1
  keytool -exportcert -keystore "$t/key.p12" -storepass:file "$t/pw" -alias xvault 2>/dev/null | sha256sum | cut -d' ' -f1 > "$t/cert"
  [ "$(wc -c < "$t/cert")" -eq 65 ]
  tar -C "$t" -cf - key.p12 pw | age -R keys/backup-recipient.txt -o "$sealed"
  cp "$t/cert" "$cert"; chmod 644 "$sealed" "$cert"
  echo "Signing key made and sealed. Its public fingerprint: $(cat "$cert")" ;;
sign)
  bt=$(ls -d "$ANDROID_HOME"/build-tools/*/ | sort -V | tail -1)
  age -d -i "$2" "$sealed" | tar -C "$t" -xf -
  "$bt/zipalign" -f 4 "$3" "$t/aligned.apk"
  "$bt/apksigner" sign --ks "$t/key.p12" --ks-type PKCS12 --ks-key-alias xvault --ks-pass "file:$t/pw" --v2-signing-enabled true --v3-signing-enabled true --out "$4" "$t/aligned.apk"
  rm -f "$4.idsig"
  # "Signer #1 certificate SHA-256 digest: ..." or, from build-tools 37, "V3.0 Signer: certificate SHA-256 digest: ..."
  "$bt/apksigner" verify --print-certs "$4" > "$t/certs"
  got=$(sed -n 's/^.*Signer.* certificate SHA-256 digest: //p' "$t/certs" | sort -u)
  if [ "$got" != "$(cat "$cert")" ]; then rm -f "$4"; echo "Signed with \"$got\", but keys/android-cert.txt says $(cat "$cert")." >&2; exit 1; fi
  chmod 644 "$4"; echo "Signed. Certificate: $got" ;;
*) sed -n '2,11p' "$0"; exit 2 ;;
esac
