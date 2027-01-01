# Monetra

A personal income and expense tracker for the Maldives: rufiyaa first, US dollars alongside, manual entry in a few taps, a dashboard and analytics, budgets, recurring bills and backups.

- **Income:** a card for each source, paid daily, weekly, monthly or irregularly. Daily income can be a different amount every day, typed straight on Home or a week at once.
- **Expenses:** name, category, who was paid, items on the receipt, tags and a note. Past names fill in the rest.
- **Coffee, Groceries, Car and Personal:** each has its own tab with entries, totals and budget. They still count in the month's spending.
- **Loans:** what you owe to banks and people, with interest, instalments, a payoff date and repayments that lower the loan and the account paid from.
- **Credit card:** what you owe, what is left to spend, and the last statement's minimum and due date. Purchases count as spending on the day; paying the card back only moves money.
- **Analytics:** by week, month, 6 months or year, compared with the period before.

It is an installable web app (PWA). Once GitHub Pages is on, open the site on your phone and add it to your home screen. It then opens full screen with its own icon and works offline.

## Your data

Entries are saved on the device in the browser's storage. Nothing is sent to a server. Use **Settings → Back up or restore** to copy a backup and move your data to another phone.

## Files

- `index.html`: the whole app
- `manifest.webmanifest`: name, icon and full-screen settings for installing
- `sw.js`: service worker that keeps the app working offline
- `icons/`: app icons
- `tools/make-artifact.py`: writes the copy that runs inside Claude
