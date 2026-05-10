import os
import telebot
from yt_dlp import YoutubeDL
import whisper

# ضع توكن البوت الخاص بك هنا (من @BotFather)
TOKEN = '7991270386:AAGHF_dO1TEienpFZPbXr8XZN3Do_E-fpf4'
bot = telebot.TeleBot(TOKEN)

# تحميل نموذج Whisper (الصغير ليكون سريعاً)
model = whisper.load_model("base")

@bot.message_handler(commands=['start'])
def welcome(message):
    bot.reply_to(message, "أهلاً بك! أرسل لي رابط فيديو من يوتيوب أو تيك توك وسأقوم بترجمته لك.")

@bot.message_handler(func=lambda message: True)
def process_video(message):
    chat_id = message.chat.id
    url = message.text
    
    if not url.startswith('http'):
        bot.send_message(chat_id, "من فضلك أرسل رابطاً صحيحاً.")
        return

    bot.send_message(chat_id, "بدأت العمل.. جاري تحميل الفيديو ومعالجته (قد يستغرق ذلك دقائق)...")

    try:
        # تحميل الفيديو
        ydl_opts = {'outtmpl': 'video.mp4', 'format': 'mp4/best'}
        with YoutubeDL(ydl_opts) as ydl:
            ydl.download([url])

        # الترجمة باستخدام الذكاء الاصطناعي
        # سيقوم Whisper بسماع الفيديو وترجمته للعربية فوراً
        result = model.transcribe("video.mp4", task="translate") 
        
        # إرسال الفيديو مع النص المترجم
        with open('video.mp4', 'rb') as video:
            bot.send_video(chat_id, video, caption=f"تمت الترجمة بنجاح:\n\n{result['text'][:1000]}")

        # حذف الفيديو من السيرفر لتوفير المساحة
        os.remove("video.mp4")
        
    except Exception as e:
        bot.send_message(chat_id, f"حدث خطأ أثناء المعالجة: {str(e)}")

bot.polling()
