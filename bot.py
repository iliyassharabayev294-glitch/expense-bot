import asyncio
from aiogram import Bot, Dispatcher, types
from aiogram.filters import Command

TOKEN = "8612888420:AAH2NJ_0twM0utT_xwxqe5TKF7hIp0i-Q7I"

bot = Bot(token=TOKEN)
dp = Dispatcher()

# список расходов: [(категория, сумма)]
expenses = []

@dp.message(Command("start"))
async def start(message: types.Message):
    await message.answer(
        "👋 Привет!\n\n"
        "Вводи расходы так:\n"
        "еда 1500\n"
        "такси 800\n\n"
        "Команды:\n"
        "/total — общая сумма\n"
        "/list — список расходов\n"
        "/clear — очистить всё"
    )

@dp.message(Command("total"))
async def total(message: types.Message):
    if not expenses:
        await message.answer("❌ Пока нет расходов")
        return

    total_sum = sum(amount for _, amount in expenses)
    await message.answer(f"💰 Общая сумма: {total_sum} тг")

@dp.message(Command("list"))
async def list_expenses(message: types.Message):
    if not expenses:
        await message.answer("❌ Список пуст")
        return

    text = "📋 Твои расходы:\n\n"
    for category, amount in expenses:
        text += f"• {category} — {amount} тг\n"

    await message.answer(text)

@dp.message(Command("clear"))
async def clear(message: types.Message):
    expenses.clear()
    await message.answer("🗑 Все расходы удалены")

@dp.message()
async def add_expense(message: types.Message):
    text = message.text.strip()

    if text.startswith("/"):
        return

    parts = text.split()

    # проверка: категория + число
    if len(parts) != 2:
        await message.answer("❌ Формат: категория сумма\nПример: еда 1500")
        return

    category, amount = parts

    if not amount.isdigit():
        await message.answer("❌ Сумма должна быть числом")
        return

    expenses.append((category, int(amount)))
    await message.answer(f"✅ Добавлено: {category} — {amount} тг")

async def main():
    await dp.start_polling(bot)

if __name__ == "__main__":
    asyncio.run(main())