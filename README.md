# osys - Orizon OS System Monitor

Just a system monitor for Debian 12 and Orizon OS.
![osys](https://i.imgur.com/zU1iFXv.png)

## Install
```bash
git clone https://github.com/publuseba/orizon-sysmon.git
sudo ./install.sh
orizon-sysmon          # or: python3 orizon-sysmon   (--version prints the version)
```

## Uninstall
```bash
sudo ./uninstall.sh            # keep user settings
sudo ./uninstall.sh --purge    # also delete ~/.config/orizon-sysmon
```
