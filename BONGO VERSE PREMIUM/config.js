/* BongoVerse Premium configuration. Replace the example values before deployment. */
window.BV_CONFIG = {
  // Telegram bot username WITHOUT the @ symbol. Configure the website domain with BotFather.
  telegramBotUsername: "YOUR_TELEGRAM_BOT_USERNAME",
  // Deployed Google Apps Script Web App URL. Must be HTTPS.
  apiUrl: "https://example.com",
  // Telegram links opened by the two buttons.
  joinTelegramUrl: "https://t.me/YOUR_PREMIUM_CHANNEL",
  extensionTelegramUrl: "https://t.me/YOUR_ADMIN_OR_RENEWAL_BOT",
  // Keep existing local service paths. Add or remove cards here.
  services: [
    { name: "Jio TV Plus", description: "Live TV & sports", icon: "▣", color: "#53b9f5", url: "./jio%201/index.html" },
    { name: "ZEE5 Worldwide", description: "Global content hub", icon: "▶", color: "#48d597", url: "./zee5%20worldwide/index.html" },
    { name: "Kids + Goldmines", description: "Entertainment hub", icon: "✦", color: "#f5c66a", url: "./extra/index.html" }
  ]
};
