import os, yt_dlp
from pyrogram import Client, filters
from pyrogram.types import InlineKeyboardMarkup, InlineKeyboardButton
from dotenv import load_dotenv
from db import DB
from player import Player

load_dotenv()
API_ID = int(os.getenv('API_ID'))
API_HASH = os.getenv('API_HASH')
STRING_SESSION = os.getenv('STRING_SESSION')
OWNER_ID = int(os.getenv('OWNER_ID'))
START_IMG = os.getenv('START_IMG')
DEV_LINK = os.getenv('DEV_LINK')
SUPPORT_GROUP = os.getenv('SUPPORT_GROUP')
UPDATES_CHANNEL = os.getenv('UPDATES_CHANNEL')
SOURCE_CODE = os.getenv('SOURCE_CODE')

db = DB('music.db')
app = Client(name='musicbot', api_id=API_ID, api_hash=API_HASH, session_string=STRING_SESSION)
player = Player(app, db)

ydl_opts = {'format': 'bestaudio', 'outtmpl': 'downloads/%(title)s.%(ext)s', 'quiet': True}

@app.on_message(filters.command('start'))
async def start(_, msg):
    buttons = [
        [InlineKeyboardButton('👨‍💻 Developer', url=DEV_LINK), InlineKeyboardButton('🧠 Source Code', url=SOURCE_CODE)],
        [InlineKeyboardButton('💬 Support', url=SUPPORT_GROUP), InlineKeyboardButton('📢 Updates', url=UPDATES_CHANNEL)]
    ]
    await msg.reply_photo(START_IMG, caption='🎶 **Welcome to YouTube Music Bot!**\nUse /play <song name> to start listening 🎧', reply_markup=InlineKeyboardMarkup(buttons))

@app.on_message(filters.command('play'))
async def play(_, msg):
    query = ' '.join(msg.command[1:]) if len(msg.command) > 1 else None
    if not query: return await msg.reply('Use /play <song name>')

    await msg.reply('🎵 Searching...')
    with yt_dlp.YoutubeDL(ydl_opts) as ydl:
        info = ydl.extract_info(f"ytsearch:{query}", download=True)['entries'][0]
        file_path = ydl.prepare_filename(info)
        db.add_song(info['title'], file_path, info.get('duration', 0))

    await msg.reply(f"✅ Added to queue: {info['title']}")
    await player.join(msg.chat.id)
    await player.play_next()

@app.on_message(filters.command('queue'))
async def queue(_, msg):
    q = db.get_queue()
    if not q:
        await msg.reply('Queue empty.')
    else:
        await msg.reply('\n'.join([f"{i+1}. {x}" for i, x in enumerate(q)]))

@app.on_message(filters.command(['skip', 'stop']))
async def control(_, msg):
    cmd = msg.command[0]
    if cmd == 'skip':
        await player.play_next()
        await msg.reply('⏭ Skipped.')
    elif cmd == 'stop':
        await player.stop()
        await msg.reply('⏹ Stopped.')

app.run()
