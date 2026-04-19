from telethon import TelegramClient, events
import asyncio
import os

api_id = 38067892
api_hash = '381bcbf2b142d7d51df51b48796f554e'
bot_token = '8027753271:AAGxzHc8INgSz9N0EhYZBtNIcTmTE8vViyo'
destination_id = -1003795695821
target_topic_id = 172 

client = TelegramClient('bot_session', api_id, api_hash)

@client.on(events.NewMessage)
async def handler(event):
    if event.is_group and event.chat_id != destination_id:
        try:
            await client.send_message(destination_id, event.message, reply_to=target_topic_id)
            print("Forward Success!")
        except Exception as e:
            print(f"Error: {e}")

async def main():
    await client.start(bot_token=bot_token)
    print("Bot is Online!")
    await client.run_until_disconnected()

if __name__ == '__main__':
    asyncio.run(main())