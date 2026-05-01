import requests
from telegram import Update
from telegram.ext import ApplicationBuilder, MessageHandler, ContextTypes, filters, CommandHandler

BOT_TOKEN = "8314215725:AAEOFnL9PsetYAi_QHeIuFRQC6h8dIU6xBQ"
WEATHER_API_KEY = "a49cb01ed9847a24276591c2305fc9b5"

def get_weather(city):
    url = f"http://api.openweathermap.org/data/2.5/weather?q={city}&appid={WEATHER_API_KEY}&units=metric"
    response = requests.get(url)

    if response.status_code != 200:
        return None

    data = response.json()

    weather = data["weather"][0]["description"].title()
    temp = data["main"]["temp"]
    feels_like = data["main"]["feels_like"]
    humidity = data["main"]["humidity"]
    wind = data["wind"]["speed"]

    return (
        f"🌆 City: {city}\n"
        f"🌡 Temperature: {temp}°C (feels like {feels_like}°C)\n"
        f"🌤 Condition: {weather}\n"
        f"💧 Humidity: {humidity}%\n"
        f"🌬 Wind Speed: {wind} m/s"
    )

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text("Send me a city name to get weather info 🌍")

async def handle_message(update: Update, context: ContextTypes.DEFAULT_TYPE):
    city = update.message.text.strip()
    weather_info = get_weather(city)

    if weather_info:
        await update.message.reply_text(weather_info)
    else:
        await update.message.reply_text("❌ City not found. Please try again.")

def main():
    app = ApplicationBuilder().token(BOT_TOKEN).build()

    app.add_handler(CommandHandler("start", start))
    app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, handle_message))

    print("Weather bot is running...")
    app.run_polling()

if __name__ == "__main__":
    main()