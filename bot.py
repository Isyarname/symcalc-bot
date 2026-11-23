import telebot
import symcalc

api_key_path = "api_key.txt"
with open(api_key_path, "r", encoding="utf-8") as f:
    api_key = f.read().strip()

bot = telebot.TeleBot(api_key)

@bot.message_handler(commands=['help', 'start'])
def send_welcome(message):
    welcome_text = (
        "Привет! Я математический бот-калькулятор.\n\n"
        "Примеры того, что я умею:\n"
        "• Арифметика и алгебра: `(2x + 3)^2 - 4x^2`\n"
        "• Тригонометрия: `sin(pi/4) + tg(pi/3)`\n"
        "• Комплексные числа: `(2 + 3i) * (1 - i)`\n"
        "• Производные и интегралы: `diff(x^3, x)` или `integrate(sin(x), x)`"
    )
    bot.reply_to(message, welcome_text)

@bot.message_handler(content_types=['text'])
def get_text_messages(message):
    text = message.text.strip()
    if 0 < len(text) < 200:
        try:
            ans, approx = symcalc.calculate(text)
            reply = f"`{ans}`"
            if approx != ans:
                reply += f"\n≈ `{approx}`"
            bot.send_message(message.chat.id, reply, parse_mode="Markdown")
            return
        except Exception as e:
            print(f"Ошибка при обработке '{text}': {e}")

    bot.send_message(message.chat.id, "Не удалось распознать выражение. Проверь скобки и синтаксис.")

if __name__ == "__main__":
    bot.infinity_polling()
