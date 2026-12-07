#!/bin/sh
set -e
REPO="publuseba/orizon-sysmon"

[ "$(id -u)" -eq 0 ] || { echo "Run as root: sudo osys-update"; exit 1; }

if [ -z "$OSYS_UPDATE_CHILD" ]; then
    SELF_TMP="$(mktemp -d)"
    cp "$0" "$SELF_TMP/update.sh"
    OSYS_UPDATE_CHILD=1 OSYS_SELF_TMP="$SELF_TMP" exec sh "$SELF_TMP/update.sh" "$@"
fi

WORK="$(mktemp -d)"
trap 'rm -rf "$WORK" "$OSYS_SELF_TMP"' EXIT

fetch() {
    if command -v curl >/dev/null 2>&1; then
        if [ -n "$2" ]; then curl -fsSL --retry 2 -A orizon-sysmon -o "$2" "$1"; else curl -fsSL --retry 2 -A orizon-sysmon "$1"; fi
    elif command -v wget >/dev/null 2>&1; then
        if [ -n "$2" ]; then wget -q -U orizon-sysmon -O "$2" "$1"; else wget -q -U orizon-sysmon -O - "$1"; fi
    else
        echo "Neither curl nor wget is installed (apt-get install curl)"; return 1
    fi
}

echo "==> Looking for the newest version of $REPO"
REF="$(fetch "https://api.github.com/repos/$REPO/releases/latest" 2>/dev/null \
      | sed -n 's/.*"tag_name": *"\([^"]*\)".*/\1/p' | head -n 1)" || REF=""
if [ -z "$REF" ]; then
    REF="$(fetch "https://api.github.com/repos/$REPO/tags?per_page=100" 2>/dev/null \
          | sed -n 's/.*"name": *"\([^"]*\)".*/\1/p' | sort -V | tail -n 1)" || REF=""
fi
[ -n "$REF" ] || REF="main"
echo "    version source: $REF"

echo "==> Downloading"
fetch "https://codeload.github.com/$REPO/tar.gz/$REF" "$WORK/src.tar.gz"
mkdir "$WORK/src"
tar -xzf "$WORK/src.tar.gz" -C "$WORK/src"
INSTALLER="$(find "$WORK/src" -name install.sh -type f | head -n 1)"
[ -n "$INSTALLER" ] || { echo "install.sh not found in the downloaded archive"; exit 1; }
NEWDIR="$(dirname "$INSTALLER")"
NEWVER="$(sed -n 's/^APP_VERSION *= *"\([^"]*\)".*/\1/p' "$NEWDIR/orizon-sysmon" 2>/dev/null | head -n 1)"
OLDVER="$(sed -n 's/^APP_VERSION *= *"\([^"]*\)".*/\1/p' /usr/lib/orizon-sysmon/orizon-sysmon 2>/dev/null | head -n 1)"
echo "    installed: ${OLDVER:-none}   new: ${NEWVER:-unknown}"

echo "==> Removing the previous version"
BACKUP="$WORK/backup"
mkdir -p "$BACKUP"
[ -d /usr/lib/orizon-sysmon ] && mv /usr/lib/orizon-sysmon "$BACKUP/lib"
rm -f /usr/bin/orizon-sysmon /usr/bin/osys-update
rm -f /usr/share/applications/org.freesof.OrizonSysmon.desktop /usr/share/applications/orizon-sysmon.desktop
find /usr/share/icons/hicolor -name 'orizon-sysmon.*' -type f -delete 2>/dev/null || true

echo "==> Installing the new version"
export DEBIAN_FRONTEND=noninteractive
if ! sh "$INSTALLER"; then
    echo "Installation failed - restoring the previous version"
    rm -rf /usr/lib/orizon-sysmon
    if [ -d "$BACKUP/lib" ]; then
        mv "$BACKUP/lib" /usr/lib/orizon-sysmon
        ln -sf /usr/lib/orizon-sysmon/orizon-sysmon /usr/bin/orizon-sysmon
        [ -f /usr/lib/orizon-sysmon/update.sh ] && ln -sf /usr/lib/orizon-sysmon/update.sh /usr/bin/osys-update
    fi
    exit 1
fi
echo "==> Done: osys ${NEWVER:-updated}"
