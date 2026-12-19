---
title: "MakerLink – Privacy Policy"
---

# MakerLink – Privacy Policy

Last updated: 19 December 2026

MakerLink is a free app by SingaporeSDK (app ID com.singaporesdk.makerlink) that connects a phone to the user's own electronics boards (ESP32, Arduino with HC-05 / HM-10 modules) to send them messages and scanned codes. This page explains what data the app uses.

## Data on your device

Your app title, subtitle and colour, quick buttons, the list of messages you sent and received, recent scanned codes, the last board you connected to and your settings (language, line ending) are stored only on your phone. Scanned codes can contain things like a Wi-Fi password or a contact card; they stay on your phone. You can clear the message list (bin button on the main screen) and the recent scans (Clear on the scan screen) at any time, and deleting the app deletes all of this data. There is no account and no sign-in.

## Bluetooth, Wi-Fi and your board

The app uses Bluetooth (BLE, and classic Bluetooth on Android) and the local Wi-Fi network only to find and talk to the board you choose. On iPhone this is the Bluetooth and Local Network permission. Messages go directly from your phone to that board; they are not sent to us or to anyone else. Over Wi-Fi the app talks to your board with plain HTTP or WebSocket on your own network, which is not encrypted, so avoid sending secrets to a board on a shared network. On Android 11 and older, the system requires location permission for Bluetooth scanning; the app does not read or store your location. On Android, while you are connected to a board over Wi-Fi, the app sends its traffic over that Wi-Fi network so it can reach the board.

## Camera

If you choose "Scan with camera", the app uses your camera to read QR codes and barcodes. The image is processed on your phone, only while you scan. No photo or video is saved, uploaded or shared. You can deny camera access and type or paste a code instead.

## Advertising

The app shows ads from Google AdMob (a banner at the top of the screen and an occasional full-screen ad when you leave the scan or board-code screen). The Google Mobile Ads SDK may collect your device's advertising ID, approximate location (from your IP address), app interactions and diagnostic data, and share them with Google and its advertising partners to show and measure ads. Learn how Google uses this data: https://policies.google.com/technologies/partner-sites

In the EEA, the UK and Switzerland, the app asks for your consent before showing personalised ads. You can change your choice at any time in Settings → Privacy options. The app does not track you across other companies' apps or websites, so on iPhone ads are not personalised. You can also reset or limit your advertising ID in your phone's settings.

## Analytics

We use Google Firebase Analytics to understand, in aggregate, how the app is used (for example which connection type people use, or where they leave the app) so we can improve it. It uses an app-instance identifier and is not linked to your identity. The content of your messages and scanned codes is never sent to analytics. Learn more: https://firebase.google.com/support/privacy

## Clipboard

The app reads the clipboard only when you tap Paste on the scan screen, to read a code you copied. The text stays on your phone.

## Location, contacts, microphone and photos

The app does not access your precise location, contacts, microphone or photo library. When a scanned code contains a contact or Wi-Fi details, they are only shown on screen and sent to your board if you choose to.

## Children

The app is made for students and hobbyists but is not directed at children under 13, and we do not knowingly collect personal data from children.

## Changes

If this policy changes, the new version will be posted on this page.

## Contact

singaporeSDK@gmail.com
