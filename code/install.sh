#!/bin/sh
set -e
[ "$(id -u)" -eq 0 ] || { echo "Run as root: sudo ./install.sh"; exit 1; }
cd "$(dirname "$0")"
apt-get install -y python3 python3-gi python3-gi-cairo gir1.2-gtk-3.0 python3-psutil policykit-1 \
    breeze-icon-theme fonts-noto-color-emoji
D=/usr/lib/orizon-sysmon
install -d "$D"
install -m 755 orizon-sysmon "$D/orizon-sysmon"
rm -f "$D/devicons.py"
for m in i18n.py flags.py; do install -m 644 "$m" "$D/$m"; done
rm -rf "$D/ui"; install -d "$D/ui"; install -m 644 ui/*.svg "$D/ui/"
install -m 755 update.sh "$D/update.sh"
ln -sf "$D/orizon-sysmon" /usr/bin/orizon-sysmon
ln -sf "$D/update.sh" /usr/bin/osys-update

(cd icons && find hicolor -type f) | while read -r f; do
    install -D -m 644 "icons/$f" "/usr/share/icons/$f"
done
command -v gtk-update-icon-cache >/dev/null 2>&1 && gtk-update-icon-cache -q -f /usr/share/icons/hicolor || true

rm -f /usr/share/applications/orizon-sysmon.desktop
install -m 644 org.freesof.OrizonSysmon.desktop /usr/share/applications/org.freesof.OrizonSysmon.desktop
command -v update-desktop-database >/dev/null 2>&1 && update-desktop-database -q /usr/share/applications || true
echo "Installed Orizon System Monitor (osys v1.2) -> run: orizon-sysmon   (update: sudo osys-update)"
