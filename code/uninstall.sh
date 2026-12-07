#!/bin/sh
set -e
[ "$(id -u)" -eq 0 ] || { echo "Run as root: sudo ./uninstall.sh"; exit 1; }
rm -f /usr/bin/orizon-sysmon /usr/bin/osys-update
rm -rf /usr/lib/orizon-sysmon
rm -f /usr/share/applications/org.freesof.OrizonSysmon.desktop /usr/share/applications/orizon-sysmon.desktop
find /usr/share/icons/hicolor -name 'orizon-sysmon.*' -type f -delete 2>/dev/null || true
command -v gtk-update-icon-cache >/dev/null 2>&1 && gtk-update-icon-cache -q -f /usr/share/icons/hicolor || true
command -v update-desktop-database >/dev/null 2>&1 && update-desktop-database -q /usr/share/applications || true
if [ "$1" = "--purge" ]; then
    for h in /home/* /root; do
        rm -rf "$h/.config/orizon-sysmon"
    done
    echo "User settings and history removed."
fi
echo "Orizon System Monitor removed. (Dependencies installed by install.sh were left in place.)"
