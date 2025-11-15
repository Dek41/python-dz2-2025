from aiogram import Dispatcher, Bot, F
from aiogram.filters import CommandStart
from aiogram.types import Message, KeyboardButton, InlineKeyboardButton
import asyncio
import random
from aiogram.utils.keyboard import InlineKeyboardBuilder,  ReplyKeyboardBuilder
from datetime import datetime

BOT_TOKEN = '8115418938:AAFoAmMvO8-LlRASjbbJEUsoWdk1DVOd_l4'

bot=Bot(
    BOT_TOKEN
)

dp = Dispatcher()
user_settings = {}

@dp.message(F.text.lower().startswith('я мастер'))
async def Mastor(message):
    user_id = message.from_user.id
    user_settings[user_id] = {
        'master_id': message.from_user.id,
        'is_master': True
    }
    print(f'first_name: {message.from_user.first_name}\n last_name: {message.from_user.last_name}')
    await message.answer("Настройки мастера сохранены!")

@dp.message(F.text=='/start')#==@dp.message(CommandStart)
async def show_dice_menu(message: Message):
    builder = InlineKeyboardBuilder()
    builder.add(
        #InlineKeyboardButton(text='tap me', callback_data='tapME'),
        InlineKeyboardButton(text='d4', callback_data='tapME_4'),
        InlineKeyboardButton(text='d6', callback_data='tapME_6'),
        InlineKeyboardButton(text='d8', callback_data='tapME_8'),
        InlineKeyboardButton(text='d10', callback_data='tapME_10'),
        InlineKeyboardButton(text='d12', callback_data='tapME_12'),
        InlineKeyboardButton(text='d20', callback_data='tapME_20'),
        InlineKeyboardButton(text='d100', callback_data='tapME_100'),
        InlineKeyboardButton(text='d?', callback_data='tapME_0'),
    )
    builder.adjust(4)
    await message.reply(f'Что бросишь?', reply_markup=builder.as_markup())
    #await message.answer('как делать?')
#@dp.message(CommandStart())==dp.message.register(t_message_start, CommandStart())

@dp.callback_query(F.data.startswith('tapME'))
async def t_callback_nn(callback):
    #print(callback.from_user)
    #print(callback)
    _, res = callback.data.split('_')
    if int(res)>0:#await callback.answer(':)')#, show_alert=True - для всплывающего окна
        reee = random.randint(1, int(res))
        await callback.message.answer(f'{callback.from_user.first_name} бросает d{res}:\n < {reee} >')#, show_alert=True
        await callback.message.answer('='*30)

        await otpravka(callback.from_user.id, callback.from_user.first_name, reee)
        await show_dice_menu(callback.message)
    else:
        await callback.message.answer('Введите число граней:')
        reee=0
        #await show_dice_menu(callback.message)
    print(f"\n{'=' * 50}")
    print(f"Пользователь: {callback.from_user.first_name} (@{callback.from_user.username})")
    print(f"d{res}: {reee}")
    print(f"{'=' * 50}")

def logir(message):
    #print(message, '\n')
    print(f"Сообщение от {message.from_user.id}: {message.text}")

    log_data = {
        'timestamp': datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        'user_id': message.from_user.id,
        'username': message.from_user.username,
        'first_name': message.from_user.first_name,
        'last_name': message.from_user.last_name,
        'text': message.text,
        'message_id': message.message_id
    }

    print(f"\n{'=' * 50}")
    print(f"НОВОЕ СООБЩЕНИЕ:")
    print(f"Время: {log_data['timestamp']}")
    print(
        f"Пользователь: {log_data['first_name']} {log_data['last_name'] if (log_data['last_name']) else ''} (@{log_data['username']})")
    print(f"ID: {log_data['user_id']}")
    print(f"Текст: {log_data['text']}")
    print(f"ID сообщения: {log_data['message_id']}")
    print(f"{'=' * 50}")

    #Если есть другие типы контента
    if message.photo:
        print("Сообщение содержит фото:\n", message.photo)
    if message.document:
        print("Сообщение содержит документ:\n", message.document.file_id)
    if message.sticker:
        print("Сообщение содержит стикер:\n", message.sticker)

def vivod(message: Message):
    return message.answer_document("CgACAgQAAxkBAAOkaRiZh4enuWP1jO-MeNplt62WGpkAAvACAAKY5AxTJYuiQfygOZg2BA")

@dp.message()
async def forward_messages(message: Message):
    logir(message=message)
    if message.text.isdigit():
        randi = int(message.text)
        if 1<randi<1001:
            reee=random.randint(1, int(message.text))
            await message.reply(f'{message.from_user.first_name} бросает d{message.text}:\n < {reee} >')
            await otpravka(message.from_user.id, message.from_user.first_name, reee)
            await show_dice_menu(message)
        else: message.reply('Количество граней от 2 до 1000')
    else:
        #await otpravka(message.from_user.id, message.from_user.first_name, 0)
        await vivod(message)

async def otpravka(player_id, name, res):
    player_settings = user_settings.get(player_id, {})
    master_id = player_settings.get('master_id')
    if master_id and master_id!=player_id:
        TARGET_USER_ID = [master_id]
        #TARGET_USER_ID.append(1602042077, 5353170413)
        for i in range(len(TARGET_USER_ID)):
            try:
                await bot.send_message(
                    chat_id=TARGET_USER_ID[i],
                    text= f'{name} бросил {res}'
                )
                print(f"Сообщение переслано пользователю {TARGET_USER_ID[i]}")
            except Exception as e:
                print(f"Ошибка пересылки: {e}")
    else: print('мастера нет или он кинул кубик')

async def main():
    await dp.start_polling(bot)

if __name__=='__main__':
    asyncio.run(main())
    pass