import asyncio
import json
from aiogram import Bot, Dispatcher, types, F
from aiogram.filters import Command
from aiogram.utils.keyboard import ReplyKeyboardBuilder

# TOKENINGIZNI SHU YERGA QO'YING
TOKEN = "7466649262:AAFg1pdlR_paFIIMVvvoL6cv8SSFnwH_pPM"

bot = Bot(token=TOKEN)
dp = Dispatcher()

def calculate_chance(user_ball, target_ball):
    diff = user_ball - target_ball
    if diff >= 0: return "95%" 
    if diff >= -10: return "70%"
    if diff >= -20: return "40%"
    return "10%"

def get_advanced_suggestions(ball, subjects):
    with open('database.json', 'r', encoding='utf-8') as f:
        data = json.load(f)
    
    res = []
    for uni in data['universities']:
        for d in uni['directions']:
            if set(subjects) == set(d['subjects']):
                g_chance = calculate_chance(ball, d['grant'])
                c_chance = calculate_chance(ball, d['contract'])
                
                text = (
                    f"🏛 **{uni['name']}**\n"
                    f"📍 Hudud: {uni['region']} | turi: {uni['type']}\n"
                    f"🎓 Yo'nalish: {d['name']} ({d['mode']})\n"
                    f"📊 **Ehtimollik:**\n"
                    f"   🟢 Grant: {g_chance}\n"
                    f"   🔵 Kontrakt: {c_chance}\n"
                    f"------------------------"
                )
                res.append(text)
    return res

@dp.message(Command("start"))
async def start(message: types.Message):
    builder = ReplyKeyboardBuilder()
    builder.button(text="Matematika va Fizika")
    builder.button(text="Kimyo va Biologiya")
    builder.adjust(1)
    
    await message.answer(
        "Salom! Men yangilangan AI maslahatchiman. ✨\n"
        "Sizga kirish ehtimolini foizlarda hisoblab beraman.\n"
        "Yo'nalishingizni tanlang:",
        reply_markup=builder.as_markup(resize_keyboard=True)
    )

@dp.message(F.text.in_(["Matematika va Fizika", "Kimyo va Biologiya"]))
async def ask_score(message: types.Message):
    await message.answer(f"Tanlandi: {message.text}\nEndi to'plagan ballingizni kiriting:")

@dp.message(lambda message: message.text.replace('.', '', 1).isdigit())
async def show_results(message: types.Message):
    ball = float(message.text)
    # Fanlarni aniqlash (hozircha sodda mantiq)
    subjects = ["Matematika", "Fizika"] 
    
    results = get_advanced_suggestions(ball, subjects)
    
    if results:
        header = f"📈 **{ball} ball uchun tahlil natijalari:**\n\n"
        await message.answer(header + "\n".join(results), parse_mode="Markdown")
    else:
        await message.answer("Afsuski, ushbu fanlar bo'yicha ma'lumot topilmadi.")

async def main():
    await dp.start_polling(bot)

if __name__ == "__main__":
    asyncio.run(main())