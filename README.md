# osys - Orizon OS System Monitor

Just a system monitor for Debian 12 and Orizon OS.
![osys](https://i.imgur.com/mG8mmbk.png)

## Install
```bash
git clone https://github.com/publuseba/orizon-sysmon.git
sudo ./install.sh
orizon-sysmon          # osys v1.2; or: python3 orizon-sysmon   (--version prints the version)
```
or just use a .deb file

## Update
```bash
sudo osys-update       # also: Settings -> Updates inside the app
```

## Uninstall
```bash
sudo ./uninstall.sh            # keep user settings
sudo ./uninstall.sh --purge    # also delete ~/.config/orizon-sysmon
```
or just delete it from your store app
