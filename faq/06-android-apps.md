# Android Apps

## How do I set default apps on FuriOS?

Go to Settings > Apps > Default Apps. Here you can set default apps for: Web, Mail, Calendar, Music, Video, Photos, Calls, and SMS.

<!-- keywords: default apps, default browser, default email -->

## How do I hide an app from the app grid on FuriOS?

Go to Settings > Apps, select the app, and toggle on Hide in App Grid to remove it from the app grid.

<!-- keywords: hide app, remove from launcher, hide from grid -->

## How do I start the Android container on FuriOS?

Go to Settings > Android and tap Start Android Container. You can enable Auto start to automatically start Android on boot. The Android toggle in Quick Settings starts and stops it as well.

<!-- keywords: android, start android, android apps, andromeda, waydroid -->

## Can I run Android apps on FuriOS?

Yes. FuriOS runs Android apps in a container called Andromeda, based on Android 13. The container is integrated with the host, so Android apps appear in the app drawer and behave like native apps. Go to Settings > Android to manage it; that panel also has a button that opens F-Droid inside the container. For apps that are not on F-Droid, people generally use Aurora Store.

<!-- keywords: android apps, play store, android support, andromeda, android container -->

## How do I share files between Linux and Android on FuriOS?

Go to Settings > Android and enable Shared Folder to enable file sharing between the Linux host and Android guest.

<!-- keywords: shared folder, android files, linux android share -->

## How do I wipe Android data on FuriOS?

Go to Settings > Android and tap Wipe data at the bottom to reset the Android container and clear all Android app data.

<!-- keywords: wipe android, reset android, clear android data -->

## How do I customize the app overview favorites on FuriOS?

Open Mobile Settings > Overview. Tap Favorites to add/remove apps that appear in your bottom favorites bar.

<!-- keywords: favorites, overview, dock apps -->

## How do I make phone calls on FuriOS?

Open the Calls app (Phone). Use the dial pad to enter numbers, or tap Contacts to call a saved contact. The app also shows call history.

<!-- keywords: phone calls, dialer, call app -->

## What happens if I toggle a hardware switch while an app is using it?

Toggling a hardware switch while an app is actively using that feature may cause unexpected behavior or app crashes. The OS loses the connection to the hardware. Usually closing and reopening the app fixes this. In rare cases, a reboot may be needed.

<!-- keywords: switch toggle, kill switch issue, hardware switch problem -->

## Why does Aurora Store say apps are unavailable?

Aurora Store requires an active Wi-Fi or mobile data connection. It is an external store that FuriLabs does not manage. While it works most of the time, it can occasionally have issues outside of our control. If apps show as "Unavailable", they may require Google Play Services or be device-restricted. It may still be possible to install them by changing the device and/or region (language) using Aurora Store's "Spoof manager".

<!-- keywords: aurora store unavailable, aurora not working, aurora store down, can't download apps -->

## Can I pay with Bitcoin or other alternative payment methods?

We do not support alternative payment methods such as Bitcoin, cryptocurrency, Venmo, Cash App, or other similar services. We accept standard credit/debit card payments through our checkout.

<!-- keywords: bitcoin, crypto, cryptocurrency, ethereum, dogecoin, venmo, cashapp, alternative payment -->

## Can I use banking apps on FuriOS?

It depends on the bank, and plenty of banking apps work as they are. The ones that do not are usually calling Google's Play Integrity API, which asks whether the phone is a Google certified Android device. The Android container on FuriOS is not one, so the check fails and the app refuses. That is the bank's choice rather than a fault in your phone, and it is worth telling your bank you want their app to work on it: pressure from customers is what moves this.

<!-- keywords: banking, bank -->

## My app is complaining about rooted Android?

The Android container on FuriOS is not rooted. What the app is really telling you is that it did not recognise the system underneath it: it ran Play Integrity, SafetyNet or its own root check, got an answer it was not expecting, and gave up. There is not much you can do from your side. Changing the device Aurora Store reports with its Spoof manager is worth a try, but an app that insists on a Google certified device will keep refusing.

<!-- keywords: root, rooted, rooting, play integrity, play integrity API -->

## Why do some Android apps refuse to run?

Apps that rely on Google's Play Integrity API, or the older SafetyNet attestation, may refuse to run, and so may tools that claim to work around those checks. This affects every Android that is not blessed by Google, not only FuriOS. It is a political problem rather than a technical one and there is no sustainable technical fix, so the most useful thing you can do is tell the app developer that you need the app to work without attestation.

<!-- keywords: play integrity, safetynet, attestation, banking app blocked, app refuses -->
