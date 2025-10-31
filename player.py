import asyncio, os
from pytgcalls import PyTgCalls
from pytgcalls.types import Update
from db import DB

class Player:
    def __init__(self, client, db: DB):
        self.client = client
        self.db = db
        self.call = PyTgCalls(client)
        self.chat_id = None
        self.call.on_stream_end()(self._on_end)

    async def _on_end(self, _: Update):
        await self.play_next()

    async def join(self, chat_id):
        self.chat_id = chat_id
        await self.call.start()

    async def play_next(self):
        song = self.db.pop_next()
        if not song: return
        input_file = song['file_path']
        await self.call.join_group_call(self.chat_id, input_file)

    async def stop(self):
        await self.call.leave_group_call(self.chat_id)
