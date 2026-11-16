/**
 * BongoVerse Premium — Google Apps Script membership lookup.
 * Set Script Properties before deployment:
 *   TELEGRAM_BOT_TOKEN = token from BotFather (keep secret)
 *   SPREADSHEET_ID = membership spreadsheet ID
 *   MEMBERS_SHEET_NAME = sheet tab name (default: Members)
 *
 * Expected columns by header (case-insensitive): telegram_id, status, expiry_date,
 * username (optional), first_name (optional). Adjust HEADER_ALIASES below to match your sheet.
 * Deploy as Web App. IMPORTANT: Telegram widget login data must be HMAC-verified server-side.
 */
const HEADER_ALIASES = {
  telegramId: ['telegram_id', 'telegram id', 'telegram user id', 'user_id', 'userid'],
  status: ['status', 'membership_status', 'member status'],
  expiry: ['expiry_date', 'expiry date', 'subscription_expiry', 'subscription expiry', 'valid_until'],
  username: ['username', 'telegram_username', 'telegram username'],
  firstName: ['first_name', 'first name', 'name', 'member_name']
};
function doPost(e) {
  try {
    const body = JSON.parse((e && e.postData && e.postData.contents) || '{}');
    if (body.action !== 'verifyTelegramLogin' || !body.telegramUser) return json_({success:false,message:'Invalid request.'});
    const user = body.telegramUser;
    if (!verifyTelegramUser_(user)) return json_({success:false,message:'Telegram verification failed.'});
    const member = findMember_(String(user.id));
    if (!member) return json_({success:true,member:null});
    const status = String(member.status || '').trim().toLowerCase();
    const expiry = member.expiry ? new Date(member.expiry) : null;
    const expiryValid = expiry && !isNaN(expiry.getTime());
    const notExpired = expiryValid && expiry.getTime() >= startOfToday_().getTime();
    const statusActive = ['active','approved','member','paid'].includes(status);
    const isActive = statusActive && notExpired;
    return json_({success:true,member:{isActive:isActive,telegramId:String(user.id),username:member.username || user.username || '',first_name:member.firstName || user.first_name || '',expiryDate:expiryValid?expiry.toISOString():null,status:isActive?'active':(status || 'inactive')}});
  } catch (err) {
    return json_({success:false,message:'Unable to check membership.'});
  }
}
function verifyTelegramUser_(user) {
  const props = PropertiesService.getScriptProperties();
  const botToken = props.getProperty('TELEGRAM_BOT_TOKEN');
  if (!botToken || !user || !user.id || !user.auth_date || !user.hash) return false;
  // Reject stale login payloads (24 hours maximum age).
  const authDate = Number(user.auth_date);
  if (!authDate || Math.abs(Math.floor(Date.now()/1000) - authDate) > 86400) return false;
  const check = Object.keys(user).filter(k => k !== 'hash' && user[k] !== undefined && user[k] !== null)
    .sort().map(k => k + '=' + user[k]).join('\n');
  const secret = Utilities.computeDigest(Utilities.DigestAlgorithm.SHA_256, botToken, Utilities.Charset.UTF_8);
  const mac = Utilities.computeHmacSha256Signature(check, secret);
  const expected = mac.map(b => ('0' + ((b + 256) % 256).toString(16)).slice(-2)).join('');
  return constantTimeEqual_(expected, String(user.hash).toLowerCase());
}
function findMember_(telegramId) {
  const props = PropertiesService.getScriptProperties();
  const spreadsheetId = props.getProperty('SPREADSHEET_ID');
  if (!spreadsheetId) throw new Error('SPREADSHEET_ID is not configured');
  const ss = SpreadsheetApp.openById(spreadsheetId);
  const sheet = ss.getSheetByName(props.getProperty('MEMBERS_SHEET_NAME') || 'Members');
  if (!sheet || sheet.getLastRow() < 2) return null;
  const values = sheet.getDataRange().getValues();
  const headers = values[0].map(v => String(v).trim().toLowerCase());
  const col = key => headers.findIndex(h => HEADER_ALIASES[key].includes(h));
  const idCol = col('telegramId');
  if (idCol < 0) throw new Error('Telegram ID column not found');
  const statusCol = col('status'), expiryCol = col('expiry'), usernameCol = col('username'), nameCol = col('firstName');
  for (let i=1;i<values.length;i++) {
    if (String(values[i][idCol]).trim() !== telegramId) continue;
    return {status:statusCol>=0?values[i][statusCol]:'',expiry:expiryCol>=0?values[i][expiryCol]:'',username:usernameCol>=0?values[i][usernameCol]:'',firstName:nameCol>=0?values[i][nameCol]:''};
  }
  return null;
}
function startOfToday_() { const d = new Date(); d.setHours(0,0,0,0); return d; }
function constantTimeEqual_(a,b) { if (a.length !== b.length) return false; let out=0; for(let i=0;i<a.length;i++) out |= a.charCodeAt(i)^b.charCodeAt(i); return out===0; }
function json_(obj) { return ContentService.createTextOutput(JSON.stringify(obj)).setMimeType(ContentService.MimeType.JSON); }
