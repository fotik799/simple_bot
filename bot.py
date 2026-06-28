import telebot
import os
import requests
import json
from dotenv import load_dotenv
from datetime import datetime

# Загрузка переменных окружения
load_dotenv()

TOKEN = os.getenv('BOT_TOKEN')
bot = telebot.TeleBot(TOKEN)

# --- Команды бота ---

@bot.message_handler(commands=['start'])
def send_welcome(message):
    """Приветственное сообщение."""
    welcome_text = (
        "👋 Привет! Я простой бот для отработки навыков.\n\n"
        "📋 *Доступные команды:*\n"
        "/start - Показать это сообщение\n"
        "/time - Текущее время\n"
        "/weather - Погода во Владивостоке\n"
        "/joke - Случайная шутка\n"
        "/about - Информация о боте\n"
        "/echo [текст] - Повторить текст"
    )
    bot.reply_to(message, welcome_text, parse_mode='Markdown')

@bot.message_handler(commands=['time'])
def get_time(message):
    """Показывает текущее время."""
    now = datetime.now().strftime("%d.%m.%Y %H:%M:%S")
    bot.reply_to(message, f"🕐 Текущее время: {now}")

@bot.message_handler(commands=['weather'])
def get_weather(message):
    """Показывает погоду (без API, просто демонстрация)."""
    # В реальном проекте здесь был бы запрос к API погоды
    weather_text = (
        "🌤️ *Погода во Владивостоке*\n"
        "Температура: +22°C\n"
        "Влажность: 65%\n"
        "Ветер: 3 м/с\n\n"
        "⚠️ Данные демонстрационные (API не подключено)"
    )
    bot.reply_to(message, weather_text, parse_mode='Markdown')

@bot.message_handler(commands=['joke'])
def get_joke(message):
    """Получает случайную шутку с открытого API."""
    try:
        # Используем бесплатный API шуток
        response = requests.get('https://api.chucknorris.io/jokes/random')
        if response.status_code == 200:
            data = response.json()
            joke = data['value']
            bot.reply_to(message, f"😂 *Шутка дня:*\n\n{joke}", parse_mode='Markdown')
        else:
            bot.reply_to(message, "😅 Не удалось получить шутку. Попробуйте позже.")
    except Exception as e:
        bot.reply_to(message, f"❌ Ошибка: {str(e)}")

@bot.message_handler(commands=['about'])
def get_about(message):
    """Информация о боте."""
    about_text = (
        "🤖 *О боте*\n\n"
        "Версия: 1.0.0\n"
        "Создан: для обучения\n"
        "Технологии: Python, pyTelegramBotAPI\n"
        "Хостинг: Fornex VPS\n"
        "Автозапуск: PM2\n\n"
        "📚 *Цель:* Отработка навыков деплоя"
    )
    bot.reply_to(message, about_text, parse_mode='Markdown')

@bot.message_handler(commands=['echo'])
def echo_message(message):
    """Повторяет текст пользователя."""
    # Получаем текст после команды
    text = message.text.replace('/echo', '').strip()
    if text:
        bot.reply_to(message, f"🔊 *Вы сказали:*\n{text}", parse_mode='Markdown')
    else:
        bot.reply_to(message, "ℹ️ Напишите текст после /echo")

@bot.message_handler(func=lambda message: True)
def handle_all_messages(message):
    """Обрабатывает все остальные сообщения."""
    bot.reply_to(
        message,
        "❓ Я не знаю такой команды.\n"
        "Используйте /start для списка команд."
    )

# --- Запуск бота ---
if __name__ == '__main__':
    print("🚀 Бот запускается...")
    print(f"📅 Время: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    print("🤖 Бот готов к работе!")
    
    try:
        bot.infinity_polling()
    except Exception as e:
        print(f"❌ Ошибка: {e}")