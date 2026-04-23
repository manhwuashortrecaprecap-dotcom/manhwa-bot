import os
from pyrogram import Client, filters

# Environment Variables se data uthana
API_ID = int(os.environ.get("API_ID"))
API_HASH = os.environ.get("API_HASH")
TOKEN = os.environ.get("BOT_TOKEN")

app = Client("ManhwaRenameBot", api_id=API_ID, api_hash=API_HASH, bot_token=TOKEN)

user_data = {}

@app.on_message(filters.document & filters.private)
async def process_doc(client, message):
    # PDF aane par file id save karna
    user_data[message.chat.id] = {'file_id': message.document.file_id}
    await message.reply("📝 Ab is PDF ka **Naya Naam** (Title) bhejiye:")

@app.on_message(filters.text & filters.private)
async def process_name(client, message):
    chat_id = message.chat.id
    if chat_id in user_data and 'file_id' in user_data[chat_id]:
        # Naya naam save karna
        user_data[chat_id]['new_name'] = message.text
        await message.reply("🖼️ Bahut badhiya! Ab iska **Thumbnail (Photo)** bhejiye:")

@app.on_message(filters.photo & filters.private)
async def process_thumb(client, message):
    chat_id = message.chat.id
    if chat_id in user_data and 'new_name' in user_data[chat_id]:
        msg = await message.reply("⏳ Processing... Please wait.")
        
        # Download aur Rename process
        photo_path = await message.download()
        file_path = await client.download_media(user_data[chat_id]['file_id'])
        
        new_file_name = user_data[chat_id]['new_name']
        if not new_file_name.lower().endswith(".pdf"):
            new_file_name += ".pdf"
            
        # Nayi file thumbnail ke saath bhejna
        await message.reply_document(
            document=file_path,
            thumb=photo_path,
            file_name=new_file_name,
            caption=f"✅ **{new_file_name}**\n\n@ManhwaBeatsT"
        )
        
        # Safai (Cleanup)
        await msg.delete()
        if os.path.exists(photo_path): os.remove(photo_path)
        if os.path.exists(file_path): os.remove(file_path)
        del user_data[chat_id]

print("🚀 Bot is Starting...")
app.run()
