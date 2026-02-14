from telegram import Update
from telegram.ext import ApplicationBuilder , MessageHandler, ContextTypes , filters , CommandHandler
from datetime import datetime , timedelta

TOKEN="8292245888:AAFQgPTaJZMwQ-hA-JUwovHB3FYAD3awggw"

schedule = {
    "14-02": "اية" ,
    "15-02":"امنة",
    "16-02":"الاء",
    "17-02":"ابرار",
    "18-02":"الاء",
    "19-02":"ابرار",
    "20-02":"مشترك",
    "21-02":"اية",
    "22-02":"امنة",
    "23-02":"الاء",
    "24-02":"ابرار",
    "25-02":"امنة",
    "26-02":"اية",
    "27-02":"مشترك",
    "28-02":"اية",
    "01-03":"امنة",
    "02-03":"الاء",
    "03-03":"ابرار",
    "04-03":"الاء",
    "05-03":"ابرار",
    "06-03":"مشترك",
    "07-03":"اية",
    "08-03":"امنة",
    "09-03":"الاء",
    "10-03":"ابرار",
    "11-03":"امنة",
    "12-03":"اية",
    "13-03":"مشترك",

}

def normalize_data(text):
    # تحويل الأرقام العربية إلى إنجليزية
    arabic_numbers = "٠١٢٣٤٥٦٧٨٩"
    english_numbers = "0123456789"

    for ar, en in zip(arabic_numbers, english_numbers):
        text = text.replace(ar, en)

    text = text.replace("/", "-").strip()
    parts = text.split("-")

    if len(parts) == 2 and parts[0].isdigit() and parts[1].isdigit():
        day = parts[0].zfill(2)
        month = parts[1].zfill(2)
        return f"{day}-{month}"

    return None

def get_relative_date(text):
    today=datetime.now()

    now=datetime.now()
    if now.hour<5:
        now=now-timedelta(days=1)
    today=now

    if text=="اليوم":
      target=today
    elif text=="بكرة" or text=="بكره":
      target=today+timedelta(days=1)
    elif text=="بعد بكرة" or text=="بعد بكره":
      target=today+timedelta(days=2)
    else:
        return None

    return target.strftime("%d-%m")

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "👮‍♀️ أهلاً بك في شرطة المطبخ 🍳\n\n"
        "اكتبي التاريخ بصيغة 00-00\n"
        "أو اكتبي: اليوم - بكرة - بعد بكرة"
    )


async def handle_message(update:Update, context:ContextTypes.DEFAULT_TYPE):
    user_input=update.message.text.strip()

    date=get_relative_date(user_input)

    if not date:
        date=normalize_data(user_input)
    if date and date in schedule:
        name=schedule[date]
        await update.message.reply_text(f" المطبخ على: {name} 👮‍♀️🍳 ")
    elif date:
        await update.message.reply_text(f"لا يوجد تكليف لهذا اليوم 👀")
    else:
        await update.message.reply_text(f"اكتبي التاريخ بصيغة صحيحة او اكتبي اليوم - بكرة - بعد بكرة ")

app=ApplicationBuilder().token(TOKEN).build()
app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND , handle_message))
app.add_handler(CommandHandler("start", start))

print("البوت شغال👮‍♀️🍳")
app.run_polling()
