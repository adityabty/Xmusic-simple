# YouTube Music Bot (VPS + String Session)

### ⚙️ Setup
```bash
sudo apt update && sudo apt install python3 ffmpeg -y
git clone <your_repo>
cd yt-music-bot
pip3 install -r requirements.txt
cp .env.example .env
nano .env  # fill your credentials
python3 main.py
```

### 💡 Features
- /play <song>
- /pause, /resume, /skip, /stop
- /queue
- /start with image & inline buttons

🎧 Powered by PyTgCalls + Pyrogram + yt-dlp
