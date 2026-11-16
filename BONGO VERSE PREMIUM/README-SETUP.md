# BongoVerse Premium dashboard

## Included
- `index.html`: responsive member portal, Telegram sign-in widget, member/non-member views, service cards and expiry display.
- `config.js`: Telegram bot username, Apps Script API URL, joining/extension links and service URLs.
- `Code.gs`: Google Apps Script membership lookup with server-side Telegram login hash verification.
- Existing service folders and assets are preserved.

## Configure
1. Open `config.js`. Set `telegramBotUsername`, `apiUrl`, `joinTelegramUrl`, `extensionTelegramUrl`, and each service URL.
2. In BotFather, configure the exact HTTPS domain hosting this website for the Telegram login widget. Telegram login widget authentication requires a domain and bot configuration.
3. Create/open the Google Apps Script project connected to the membership spreadsheet. Copy `Code.gs` into it.
4. In Apps Script **Project Settings → Script Properties**, set `TELEGRAM_BOT_TOKEN`, `SPREADSHEET_ID`, and optionally `MEMBERS_SHEET_NAME`. Keep the bot token secret; do not put it in `config.js`.
5. Ensure the member sheet has a header row containing a Telegram numeric ID column (`telegram_id` / `Telegram ID`), a status column (`status`), and an expiry column (`expiry_date` / `Expiry Date`). Optional columns: `username`, `first_name`. If your current sheet uses different headings, edit `HEADER_ALIASES` in `Code.gs`.
6. Deploy the Apps Script as a Web App and put its URL in `config.js`. Test with a real Telegram account and real membership records. Review deployment access settings and your organization's data/security requirements before going live.
7. Host the project on HTTPS. Telegram login does not work correctly from a `file://` page.

## Important behavior and limits
- The “Preview dashboard (demo only)” button is for visual testing only and does not authenticate anyone. Remove it before public launch if you do not want demo access.
- The included API checks Telegram's signed login payload and reads the membership sheet. It does not create a persistent session or proxy the service URLs. A user can still manually open a service URL if that service itself is not protected. If those service pages must be private, protect them separately.
- The frontend currently expects the Apps Script response to have `{ success: true, member: { isActive, telegramId, username, first_name, expiryDate, status } }`.
- Telegram IDs are compared as text. Make sure the spreadsheet stores the numeric Telegram user ID, not only a username.
- Expiry date parsing depends on the spreadsheet cell value; test timezone/date behavior with your actual sheet.
