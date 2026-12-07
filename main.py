import os
import asyncio
from aiohttp import web
from pyrogram import Client, filters

BOT_TOKEN = os.environ.get("TG_BOT_TOKEN")
API_ID = int(os.environ.get("APP_ID"))
API_HASH = os.environ.get("API_HASH")
CHANNEL_ID = int(os.environ.get("CHANNEL_ID"))
OWNER_ID = int(os.environ.get("OWNER_ID"))

app = Client("MovieBot", api_id=API_ID, api_hash=API_HASH, bot_token=BOT_TOKEN)

@app.on_message(filters.command("start") & filters.private)
async def start_cmd(client, message):
    if len(message.command) > 1:
        try:
            msg_id = int(message.command[1])
            await client.copy_message(chat_id=message.chat.id, from_chat_id=CHANNEL_ID, message_id=msg_id)
        except Exception as e:
            await message.reply_text("❌ ফাইলটি পাওয়া যায়নি বা ডিলিট হয়ে গেছে।")
    else:
        await message.reply_text("🎬 **Movie House Bot**-এ স্বাগতম!\n\nযেকোনো মুভি পেতে চ্যানেলের লিংকে ক্লিক করুন।")

@app.on_message(filters.private & filters.user(OWNER_ID) & ~filters.command("start"))
async def save_file(client, message):
    sent = await message.copy(chat_id=CHANNEL_ID)
    bot_user = await client.get_me()
    link = f"https://t.me{bot_user.username}?start={sent.id}"
    await message.reply_text(f"✅ **ফাইল সেভ হয়েছে!**\n\n🔗 আপনার শেয়ারিং লিংক:\n`{link}`")

async def web_handler(request):
    return web.Response(text="Movie House Bot is Running!")

async def main():
    server = web.Application()
    server.router.add_get("/", web_handler)
    runner = web.AppRunner(server)
    await runner.setup()
    await web.TCPSite(runner, "0.0.0.0", 8080).start()
    await app.start()
    print("Bot Started Successfully!")
    await asyncio.Event().wait()

if __name__ == "__main__":
    asyncio.run(main())
