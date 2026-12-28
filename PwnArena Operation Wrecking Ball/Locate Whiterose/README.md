# Challenge 11: Locate Whiterose

![Date](https://img.shields.io/badge/Date-26.12.2026-brightgreen.svg)  
![Value](https://img.shields.io/badge/Value-150-blue.svg) 

## Description 

NOTE: Flag format is pwn{city.country}

Our lead from the previous challenge: [9 Beacons, 9 killswitchs , Save us](https://github.com/BaadMaro/CTF/tree/main/PwnArena%20Operation%20Wrecking%20Ball/9%20Beacons%2C%209%20killswitchs%20%2C%20Save%20us)
- Access to whiterose-laptop files in Implants http://162.243.90.43:44344/implants.php

## Detailed solution 

http://162.243.90.43:44344/implants.php

<img width="1058" height="44" alt="image" src="https://github.com/user-attachments/assets/556b20fb-0685-4a25-a954-6c32861425ce" />

click `browse` redirects us to http://162.243.90.43:44344/files.php?b=f0c7a2

<img width="2559" height="1471" alt="image" src="https://github.com/user-attachments/assets/98345a12-cb49-482c-9035-0166887178a7" />

Here is a list of different files (the ones I visited in my history)

```
/
/etc
/etc/apt
/etc/fstab
/etc/group
/etc/hostname
/etc/hosts
/etc/lsb-release
/etc/machine-id
/etc/NetworkManager
/etc/os-release
/etc/passwd
/etc/resolv.conf
/etc/shells
/etc/ssh
/etc/ssh/ssh_config
/etc/sudoers.d
/etc/systemd
/etc/timezone
/home
/home/whiterose
/home/whiterose/.bash_history
/home/whiterose/.bash_logout
/home/whiterose/.bashrc
/home/whiterose/.cache
/home/whiterose/.cache/fontconfig
/home/whiterose/.cache/google-chrome
/home/whiterose/.cache/google-chrome/Default
/home/whiterose/.cache/google-chrome/Default/Cache
/home/whiterose/.cache/google-chrome/Default/Cache/Cache_Data
/home/whiterose/.cache/google-chrome/Default/Cache/Cache_Data/0b797e74419d
/home/whiterose/.cache/google-chrome/Default/Cache/Cache_Data/116134f790c9
/home/whiterose/.cache/google-chrome/Default/Cache/Cache_Data/340e6dbfd8c5
/home/whiterose/.cache/google-chrome/Default/Cache/Cache_Data/799d485b68e4
/home/whiterose/.cache/google-chrome/Default/Cache/Cache_Data/84739b5af9f5
/home/whiterose/.cache/google-chrome/Default/Cache/Cache_Data/898a89c979d0
/home/whiterose/.cache/google-chrome/Default/Cache/Cache_Data/abdc7bf5fa4f
/home/whiterose/.cache/google-chrome/Default/Cache/Cache_Data/b02ad79d2590
/home/whiterose/.cache/google-chrome/Default/Cache/Cache_Data/d73447445322
/home/whiterose/.cache/google-chrome/Default/Cache/Cache_Data/dfe4332cae84
/home/whiterose/.cache/mesa_shader_cache
/home/whiterose/.cache/mozilla
/home/whiterose/.cache/thumbnails
/home/whiterose/.cache/thumbnails/large
/home/whiterose/.cache/thumbnails/large/0c312379841a04d0.png
/home/whiterose/.cache/thumbnails/large/155f9ca4c8904490.png
/home/whiterose/.cache/thumbnails/large/26487eaa99d6bdf5.png
/home/whiterose/.cache/thumbnails/large/2f4dcfccc40bbe24.png
/home/whiterose/.cache/thumbnails/large/3de3a4799e28b0a2.png
/home/whiterose/.cache/thumbnails/large/529eb26b695f2391.png
/home/whiterose/.cache/thumbnails/large/549165314af66a17.png
/home/whiterose/.cache/thumbnails/large/5f5c3819d15cadf1.png
/home/whiterose/.cache/thumbnails/large/64035cf455cc86c8.png
/home/whiterose/.cache/thumbnails/large/9918a45a03c6cd9d.png
/home/whiterose/.cache/thumbnails/large/a25560415fe9852f.png
/home/whiterose/.cache/thumbnails/large/aaf3bd1b80961526.png
/home/whiterose/.cache/thumbnails/large/b8b8b449ae39472d.png
/home/whiterose/.cache/thumbnails/large/dddc474525b4d05a.png
/home/whiterose/.config
/home/whiterose/.config/autostart
/home/whiterose/.config/Code
/home/whiterose/.config/Code/User
/home/whiterose/.config/Code/User/keybindings.json
/home/whiterose/.config/Code/User/settings.json
/home/whiterose/.config/Code/User/workspaceStorage
/home/whiterose/.config/Code/User/workspaceStorage/06b46f8d23bb
/home/whiterose/.config/Code/User/workspaceStorage/06b46f8d23bb/state.vscdb
/home/whiterose/.config/Code/User/workspaceStorage/2697d2b0e962
/home/whiterose/.config/Code/User/workspaceStorage/83ff616b8c3e
/home/whiterose/.config/Code/User/workspaceStorage/8ca0aaecf795
/home/whiterose/.config/Code/User/workspaceStorage/c4163302515e
/home/whiterose/.config/Code/User/workspaceStorage/ea2dc6842207
/home/whiterose/.config/dconf
/home/whiterose/.config/google-chrome
/home/whiterose/.config/gtk-3.0
/home/whiterose/.config/HiveClient
/home/whiterose/.config/HiveClient/agent.conf
/home/whiterose/.config/HiveClient/state.json
/home/whiterose/.config/mimeapps.list
/home/whiterose/.config/user-dirs.dirs
/home/whiterose/.gitconfig
/home/whiterose/.local
/home/whiterose/.local/share
/home/whiterose/.local/share/keyrings
/home/whiterose/.local/share/recently-used.xbel
/home/whiterose/.local/share/Trash
/home/whiterose/.local/share/Trash/files
/home/whiterose/.local/share/Trash/files/old_build.log
/home/whiterose/.local/share/Trash/info
/home/whiterose/.local/share/Trash/info/old_build.log.trashinfo
/home/whiterose/.mozilla
/home/whiterose/.profile
/home/whiterose/.selected_editor
/home/whiterose/.ssh
/home/whiterose/.ssh/config
/home/whiterose/.ssh/id_ed25519.pub
/home/whiterose/.ssh/known_hosts
/home/whiterose/.vimrc
/home/whiterose/Desktop
/home/whiterose/Desktop/hivebeacon.desktop
/home/whiterose/dev
/home/whiterose/dev/hivebeacon
/home/whiterose/dev/hivebeacon/hivebeacon
/home/whiterose/dev/hivebeacon/Makefile
/home/whiterose/dev/hivebeacon/notes_build.txt
/home/whiterose/dev/hivebeacon/README.md
/home/whiterose/dev/hivebeacon/src
/home/whiterose/dev/hivebeacon/src/comms.c
/home/whiterose/dev/hivebeacon/src/comms.h
/home/whiterose/dev/hivebeacon/src/main.c
/home/whiterose/dev/release
/home/whiterose/dev/release/vault_pub.pem
/home/whiterose/Documents
/home/whiterose/Documents/cv_whiterose_2024.txt
/home/whiterose/Documents/invoice_hosting_nov.txt
/home/whiterose/Documents/notes.md
/home/whiterose/Documents/todo_personal.txt
/home/whiterose/Downloads
/home/whiterose/Downloads/go1.21.5.linux-amd64.tar.gz.part
/home/whiterose/Downloads/ida_free.run
/home/whiterose/Downloads/invoice.pdf
/home/whiterose/Pictures
/home/whiterose/Pictures/avatar.jpg
/home/whiterose/Pictures/Screenshot_2026-11-10.png
/home/whiterose/Pictures/Screenshot_2026-11-11.png
/home/whiterose/Pictures/Screenshot_2026-11-12.png
/home/whiterose/Pictures/Screenshot_2026-11-13.png
/home/whiterose/Pictures/Screenshot_2026-11-14.png
/root
/root/.bash_history
/var
/var/log
/var/log/alternatives.log
/var/log/apt
/var/log/apt/history.log
/var/log/apt/term.log
/var/log/auth.log
/var/log/boot.log
/var/log/cups
/var/log/cups/access_log
/var/log/dpkg.log
/var/log/faillog
/var/log/gdm3
/var/log/gdm3/greeter.log
/var/log/journal
/var/log/journal/9c4e2b7a1f0d4a6c8e3b5d7f2a1c9e04
/var/log/journal/9c4e2b7a1f0d4a6c8e3b5d7f2a1c9e04/system.journal
/var/log/kern.log
/var/log/syslog
/var/log/syslog.1
/var/log/wpa_supplicant.log
/var/log/wtmp
/var/log/Xorg.0.log
```

`/home/whiterose/.bash_history` 107.170.32.77 is a DigitalOcean IP, so It's no related to whiterose's location

```
cd ~/dev/hivebeacon
git pull
make linux
./hivebeacon --server 107.170.32.77 --test
ps aux | grep hive
nmcli dev wifi list
nmcli -g NAME connection show
journalctl -u NetworkManager --since yesterday
systemctl --user status hiveclient
cat ~/.config/HiveClient/agent.conf
./hivebeacon --register --panel
curl -s http://127.0.0.1:8090/ -I
history -c
ssh ops@cdn-sync-04.ghostpro.to
sudo apt update
clear
```

`/var/log/wpa_supplicant.log` has connected WIFIs with names and mac addresses, which can help us try to do some OSINT

<img width="2179" height="801" alt="image" src="https://github.com/user-attachments/assets/9420b670-68eb-40e0-8869-dbe58488821a" />

```
2026-11-14 10:02:51.334: wlp3s0: SME: Trying to authenticate with 00:08:a1:ac:49:ae (SSID='hotel TRECIUS' freq=2437 MHz)
2026-11-14 10:02:51.389: wlp3s0: Trying to associate with 00:08:a1:ac:49:ae (SSID='hotel TRECIUS' freq=2437 MHz)
2026-11-14 10:02:51.512: wlp3s0: Associated with 00:08:a1:ac:49:ae
2026-11-14 10:02:51.998: wlp3s0: CTRL-EVENT-CONNECTED - Connection to 00:08:a1:ac:49:ae completed [id=0 id_str=]
2026-11-14 23:41:10.067: wlp3s0: CTRL-EVENT-DISCONNECTED bssid=00:08:a1:ac:49:ae reason=3 locally_generated=1
2026-11-23 16:19:04.220: wlp3s0: SME: Trying to authenticate with 00:08:a1:b9:5f:f9 (SSID='Klub RE' freq=2412 MHz)
2026-11-23 16:19:04.301: wlp3s0: Trying to associate with 00:08:a1:b9:5f:f9 (SSID='Klub RE' freq=2412 MHz)
2026-11-23 16:19:04.455: wlp3s0: Associated with 00:08:a1:b9:5f:f9
2026-11-23 16:19:04.902: wlp3s0: CTRL-EVENT-CONNECTED - Connection to 00:08:a1:b9:5f:f9 completed [id=1 id_str=]
2026-11-23 19:52:33.713: wlp3s0: CTRL-EVENT-DISCONNECTED bssid=00:08:a1:b9:5f:f9 reason=3 locally_generated=1
2026-11-30 12:07:45.118: wlp3s0: SME: Trying to authenticate with 00:09:5b:d5:16:ac (SSID='milonga' freq=2462 MHz)
2026-11-30 12:07:45.190: wlp3s0: Trying to associate with 00:09:5b:d5:16:ac (SSID='milonga' freq=2462 MHz)
2026-11-30 12:07:45.344: wlp3s0: Associated with 00:09:5b:d5:16:ac
2026-11-30 12:07:45.820: wlp3s0: CTRL-EVENT-CONNECTED - Connection to 00:09:5b:d5:16:ac completed [id=2 id_str=]
2026-11-30 15:33:58.471: wlp3s0: CTRL-EVENT-DISCONNECTED bssid=00:09:5b:d5:16:ac reason=3 locally_generated=1
```

I used https://wigle.net/ to search for those WIFIs and I got a match

<img width="1807" height="886" alt="image" src="https://github.com/user-attachments/assets/e8c51781-0c70-4e85-8a03-40fbab2ed304" />

I also did a check with `Claude` to match the location. It confirmed the same city

- **Trecius** is a distinctive name, and it matches a guesthouse on ul. Tomasza 18 in Kraków. 
- **Klub RE** matches a bar and concert venue at ul. św. Krzyża 4, also in Kraków's Old Town.

## Flag

```
pwn{krakow.poland}
```
