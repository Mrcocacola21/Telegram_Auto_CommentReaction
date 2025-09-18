import asyncio
from telethon import TelegramClient, events
from telethon.tl.functions.channels import GetFullChannelRequest
from telethon.tl.functions.messages import GetDiscussionMessageRequest, SendReactionRequest
from telethon.tl.types import ReactionEmoji   # 👈 вот это добавляем

#Берем циферки с core.telegram.org/api
api_id = 12345
api_hash = ""

client = TelegramClient("my_session", api_id, api_hash)

#Внизу пишем ID канала можно взять через @getidsbot и сообщение в СOMMENT_TEXT
CHANNEL_ID = -12345
COMMENT_TEXT = ""

@client.on(events.NewMessage(chats=CHANNEL_ID))
async def handler(event):
    try:
        linked = await client(GetFullChannelRequest(event.chat_id))
        if linked.full_chat.linked_chat_id:
            discussion_chat_id = linked.full_chat.linked_chat_id

            # достаём сообщение-обсуждение, связанное с постом
            discussion = await client(GetDiscussionMessageRequest(
                peer=event.chat_id,
                msg_id=event.id
            ))

            if discussion.messages:
                discussion_msg_id = discussion.messages[0].id

                # задержка
                await asyncio.sleep(5)

                # комментируем под постом
                await client.send_message(
                    discussion_chat_id,
                    COMMENT_TEXT,
                    reply_to=discussion_msg_id
                )

                # ставим реакцию 💘 на пост в канале(или любую другую смотрите документацию ReactionEmoji)
                await client(SendReactionRequest(
                    peer=event.chat_id,
                    msg_id=event.id,
                    reaction=[ReactionEmoji(emoticon="💘")]
                ))

                print(f"✅ Коммент и реакция отправлены под постом {event.id}")
            else:
                print("⚠️ Не удалось найти связанное сообщение в обсуждении.")
        else:
            print("❌ У этого канала нет чата для комментариев.")
    except Exception as e:
        print("Ошибка:", e)

client.start()
print("Бот запущен!")
client.run_until_disconnected()
