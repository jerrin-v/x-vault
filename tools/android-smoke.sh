#!/bin/sh
# Opens the finished app on a test phone: it passes when X Vault's page comes up inside it and nothing crashes.
#   sh tools/android-smoke.sh <X-Vault.apk> <version>
set -u
id=io.github.jerrinv.xvault
adb install -r "$1" || exit 1
adb logcat -c
adb shell am start -W -n $id/.MainActivity
i=0
while [ $i -lt 60 ]; do
  if adb logcat -d | grep -q "XVault.*page ready $2"; then
    sleep 8
    if [ -n "$(adb shell pidof $id)" ] && ! adb logcat -d -b crash | grep -q $id; then echo "X Vault v$2 opens"; exit 0; fi
    break
  fi
  i=$((i + 1)); sleep 3
done
echo "::error::X Vault v$2 did not open on the test phone, so it was not released"
adb logcat -d -b crash | tail -40
exit 1
