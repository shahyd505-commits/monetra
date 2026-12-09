# Monetra

A personal income and expense tracker for the Maldives: rufiyaa first, US dollars alongside, manual entry in a few taps, a card for each income source, budgets, recurring bills and backups.

It is an installable web app (PWA). Once GitHub Pages is on, open the site on your phone and add it to your home screen. It then opens full screen with its own icon and works offline.

## Your data

Entries are saved on the device in the browser's storage. Nothing is sent to a server. Use **Settings → Back up or restore** to copy a backup and move your data to another phone.

## Files

- `index.html`: the whole app
- `manifest.webmanifest`: name, icon and full-screen settings for installing
- `sw.js`: service worker that keeps the app working offline
- `icons/`: app icons
