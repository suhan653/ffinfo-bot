import logging
import asyncio
import requests
from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import ApplicationBuilder, CommandHandler, MessageHandler, ContextTypes, filters
import nest_asyncio

nest_asyncio.apply()

TOKEN = "8180786697:AAGtQvEa8KmnF5Dgacy1a0G9b5_fttOdb0Y"
ALLOWED_GROUP_IDS = [-1002723656507, -1002812681965]
GROUP_LINK = "https://t.me/URxALL"
CREDIT = "@URxRAII"

logging.basicConfig(level=logging.INFO)

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text("👋 Hello! Send `Get <uid>` to fetch Free Fire info.", parse_mode='Markdown')

def is_valid_uid(text):
    return text.startswith("Get ") and text[4:].strip().isdigit()

async def handle_message(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if update.message.chat.type == "private":
        button = InlineKeyboardMarkup([[InlineKeyboardButton("JOIN 🔗", url=GROUP_LINK)]])
        return await update.message.reply_text("❌ This bot only works in group.\nClick below to join 👇", reply_markup=button)

    if update.message.chat.id not in ALLOWED_GROUP_IDS:
        return

    if not is_valid_uid(update.message.text):
        return

    uid = update.message.text.split(" ")[1]
    region = "ind"

    waiting = await update.message.reply_text("⏳ Please wait...")

    try:
        response = requests.get(f"https://godjexarinfoffapi.vercel.app/player-info?uid={uid}&region={region}")
        data = response.json()

        if "basicInfo" not in data:
            await waiting.edit_text("⚠️ UID not found or API error.")
            return

        b = data["basicInfo"]
        p = data["profileInfo"]
        c = data["clanBasicInfo"]
        l = data["captainBasicInfo"]
        pt = data["petInfo"]
        s = data["socialInfo"]
        d = data["diamondCostRes"]
        cr = data["creditScoreInfo"]

        msg = f"""*🔍 Free Fire Account Info*
━━━━━━━━━━━━━━━━━━━━
*📛 ACCOUNT INFO*
├─ Name: `{b.get('nickName', '-')}`
├─ UID: `{b.get('uid', '-')}`
├─ Level: `{b.get('level', '-')}` (Exp: `{b.get('exp', '-')}`)
├─ Region: `{b.get('region', '-')}`
├─ Likes: `{b.get('likeNum', '-')}`
├─ Prime Level: `{b.get('primeLevel', '-')}`
├─ Diamonds Topped Up: `{d.get('totalDiamond', '-')}`
├─ Honor Score: `{cr.get('honourScore', '-')}`
├─ Celebrity: `{b.get('isStar', '-')}`
├─ Evo Badge: `{b.get('evoAccessBadge', '-')}`
├─ Title: `{b.get('title', '-')}`
└─ Signature: `{s.get('signature', '-')}`

*🕹 ACCOUNT ACTIVITY*
├─ Last Login: `{b.get('lastLoginTime', '-')}`
├─ Created At: `{b.get('createTime', '-')}`
├─ Most Recent OB: `{p.get('recentObName', '-')}`
├─ Fire Pass: `{p.get('firePass', '-')}`
├─ BP Badges: `{p.get('currentBpBadge', '-')}`
├─ BR Rank: `{p.get('brRank', '-')}`
└─ CS Points: `{p.get('csPoint', '-')}`

*📦 ACCOUNT OVERVIEW*
├─ Avatar ID: `{b.get('headId', '-')}`
├─ Banner ID: `{b.get('bannerId', '-')}`
├─ Pin ID: `{b.get('pinId', '-')}`
├─ Equipped Skills: `{p.get('equipedCharacterSkillIds', '-')}`
├─ Gun Skin: `{p.get('equipedGunSkinId', '-')}`
├─ Animation: `{p.get('equipedAnimationId', '-')}`
├─ Transform Animation: `{p.get('transformAnimationId', '-')}`
└─ Outfits: `{p.get('equipedOutfits', '-')}`

*🐶 PET DETAILS*
├─ Equipped: `{pt.get('isEquip', '-')}`
├─ Name: `{pt.get('petNickName', '-')}`
├─ Exp: `{pt.get('petExp', '-')}`
└─ Level: `{pt.get('petLevel', '-')}`

*🏰 GUILD INFO*
├─ Name: `{c.get('name', '-')}`
├─ ID: `{c.get('id', '-')}`
├─ Level: `{c.get('level', '-')}`
├─ Live Members: `{c.get('onlineNum', '-')}`
└─ Leader Info:
    ├─ Name: `{l.get('nickName', '-')}`
    ├─ UID: `{l.get('uid', '-')}`
    ├─ Level: `{l.get('level', '-')}` (Exp: `{l.get('exp', '-')}`)
    ├─ Title: `{l.get('title', '-')}`
    ├─ Created At: `{l.get('createTime', '-')}`
    ├─ Last Login: `{l.get('lastLoginTime', '-')}`
    ├─ BP Badges: `{l.get('currentBpBadge', '-')}`
    ├─ BR Points: `{l.get('brPoint', '-')}`
    └─ CS Points: `{l.get('csPoint', '-')}`

━━━━━━━━━━━━━━━━━━━━
_Credit: {CREDIT}_
"""
        await waiting.edit_text(msg, parse_mode="Markdown")
    except Exception as e:
        await waiting.edit_text(f"⚠️ Error occurred:\n`{e}`", parse_mode="Markdown")

async def main():
    app = ApplicationBuilder().token(TOKEN).build()
    app.add_handler(CommandHandler("start", start))
    app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, handle_message))
    print("✅ Bot is running...")
    await app.run_polling()

if __name__ == "__main__":
    asyncio.run(main())