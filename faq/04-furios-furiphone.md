# FuriOS / FuriPhone

## How do I enable automatic screen brightness on FuriOS?

Go to Settings > Power and toggle on Automatic Screen Brightness to adjust screen brightness based on the surrounding light.

<!-- keywords: auto brightness, automatic brightness, adaptive brightness -->

## How do I view installed apps on FuriOS?

Go to Settings > Apps. You'll see a searchable list of all installed applications. Tap an app to view its details and permissions.

<!-- keywords: installed apps, app list, apps -->

## How do I install Android apps on FuriOS?

Open Aurora Store or F-Droid inside the Android container to browse and install Android apps. Once installed, app icons automatically appear in your Phosh app drawer alongside native Linux apps - no extra steps needed!

<!-- keywords: aurora store, f-droid, android app install -->

## How do I see which Android apps are installed on FuriOS?

Go to Settings > Android and expand Installed Apps to see all Android apps installed in the container.

<!-- keywords: installed android apps, android app list -->

## How do I check what version of FuriOS I have?

Go to Settings > System > About to see your FuriOS version, hardware info (MediaTek Dimensity 900, Mali-G68 MC4 GPU, 7.5 GiB RAM), and device name.

<!-- keywords: version, furios version, software version, about -->

## How do I check for software updates on FuriOS?

Go to Settings > System > Software Updates or open Upgrades from the app drawer to check for and install updates.

<!-- keywords: software updates, update phone, system updates -->

## How do I check CPU and memory usage on FuriOS?

Open the Usage app. View tabs for Performance (CPU, memory graphs), Storage (disk usage), and Power (battery and power info).

<!-- keywords: cpu usage, memory usage, system monitor -->

## How do I install apps on FuriOS?

Open the Software app (GNOME Software) to browse and install Linux apps. The Software app handles all permissions automatically - just click Install and enter your password when prompted. For Android apps, use Aurora Store or F-Droid in the Android container.

<!-- keywords: install apps, app store, software -->

## How do I install packages from the terminal on FuriOS?

Use sudo apt install package-name to install packages from the command line. For example: sudo apt install htop. The sudo command grants administrator privileges and will prompt for your password. Use sudo apt update first to refresh the package list.

<!-- keywords: apt, apt-get, terminal install, command line install -->

## What is sudo on FuriOS?

sudo (superuser do) lets you run commands with administrator privileges. Prefix any command with sudo to run it as root, e.g., sudo apt update. You'll be prompted for your user password. The Software app uses sudo automatically behind the scenes.

<!-- keywords: sudo, root, administrator, superuser -->

## What operating system do Furi Labs phones run?

Our phones run FuriOS, a Debian-based Linux mobile operating system. It uses the Phosh graphical shell and supports both native Linux apps and Android apps via a container running LineageOS 20.

<!-- keywords: os, operating system, linux, furios -->

## How do I connect to my phone over SSH?

Settings > System > Secure Shell has a toggle. If the row is not there, install the server first with sudo apt install openssh-server -y, then turn it on.

Over Wi-Fi: find the phone's address at Settings > Wi-Fi, tap the connected network and read the IPv4 Address on the Details tab. Then run ssh furios@that-address from your computer.

Over the USB cable: install usb-tethering as well (sudo apt install usb-tethering -y), set Settings > USB to RNDIS, plug in the cable and run ssh furios@10.15.19.82. That address is the phone. Your computer picks up an address in the same range by DHCP.

The username is furios. The same details work for SFTP, which is the easiest way to move files: sftp://furios@phone-address in Nautilus, or any SFTP client.

<!-- keywords: ssh, remote access, secure shell, ssh connect, sftp, enable ssh, ssh into phone, rndis, usb ssh -->

## Are other operating systems supported?

The Furi Labs team is simply not big enough to support other operating systems other than FuriOS which is fine tuned for our products such as the FLX1. While users are welcome to port other operating systems to the device and use it as they wish, our team does not have enough man power to support this.

<!-- keywords: other operating systems, ubuntu touch, postmarketos, lineage, dual boot -->

## How do I copy files to and from my phone over USB?

FuriOS presents its storage over MTP, so the phone appears on your computer as a device rather than a removable disk. Go to Settings > USB and set the USB state to MTP. MTP does not always expose every subfolder, depending on the computer: if folders are missing, use SFTP instead, which shows the whole filesystem. The SSH entry has the steps.

<!-- keywords: mtp, copy files, usb file transfer, mtp folders missing, sftp -->

## I bricked my phone because I did something

You can boot into the recovery environment and do a factory reset which should get the device to a working state

<!-- keywords: bricked, broken phone, will not boot, dead phone, recover -->

## Whats the difference between the stable and testing branches?

The two branches are production and staging. Production is the one you are on and the one you want: it is FuriOS as it ships. Staging is for internal QA only. It is not supported, it can break, and what is in it can change or disappear without warning.

<!-- keywords: production, staging, branches, stable, testing, which branch -->

## How can I use the Ticket Box feature?

Open up the app Mobile Settings Scroll to Lockscreen and enable ticket box Select a directory to place your PDF's

<!-- keywords: ticket box, tickets, support ticket, quick setting -->

## How do I open up the keyboard manually

You can open the keyboard by holding on the navigation bar at the bottom of the screen

<!-- keywords: keyboard, on screen keyboard, osk, open keyboard, home bar -->

## How do I back up my phone?

Back up before every monthly update. The backup is pulled from a computer over SSH, so set SSH up on the phone first, which the SSH entry covers. Then on your computer, change to the folder where you want the backup kept and run scp -r furios@phone-address:/home/furios . That copies your whole home directory, which is where your files, photos and settings live.

<!-- keywords: backup, back up, scp, copy home directory, before update -->

## Is the device carrier unlocked?

All Furi Labs devices are carrier unlocked internationally.

<!-- keywords: carrier unlocked, sim lock, unlocked, network lock -->

## Where is the documentation?

These FAQs are the documentation. See the 'How do I contribute to the FAQ?' FAQ.

<!-- keywords: documentation,manual -->

## Which phone do I have, FLX1, FLX1s or FLX1X?

Open Console and run cat /usr/lib/furios/device/codename. krypton is the FLX1, radon is the FLX1s and radonx is the FLX1X. Settings > System > About shows the model as well. It is worth checking before you follow any answer about hardware, because the three phones differ.

<!-- keywords: which model, codename, krypton, radon, radonx, identify phone -->

## Can I reboot straight into recovery from FuriOS?

Power the phone off, then power it on while holding Volume Up. FuriOS has no option to reboot straight into recovery, so the phone has to be off first.

<!-- keywords: reboot to recovery, boot recovery from the os -->

## My phone only shows the charging animation and will not boot

That screen is the charger UI, which runs when the phone was powered on by the charger rather than by you. Unplug the cable and hold the power button to start the phone normally. If it comes back to the same screen, boot into recovery with Volume Up and use the Terminal entry to read the logs, or raise a ticket at https://furilabs.com/tickets/

<!-- keywords: charging screen, stuck on battery icon, will not boot, charging animation -->

## I enabled an experiment and now the system is broken

Step back whatever you switched on, and if that does not get you running again, open a ticket at https://furilabs.com/tickets/ saying what you changed and what happened. Experimental features are exactly that: they can leave the system in a state that is quicker for us to untangle with you than for you to guess at alone.

<!-- keywords: experiments, broken after enabling a feature, experimental features, system broken -->
