import telebot
import whisper
import os
import yt_dlp
import time

# بياناتك الأساسية
API_TOKEN = '7991270386:AAGHF_dO1TeienpFZPbXr8XZN3Do_E-fpf4'
CREATOR_NAME = "Diablo"
INSTA_URL = "https://instagram.com/of65i"

# إعداد البوت
bot = telebot.TeleBot(API_TOKEN, threaded=False)

# تحميل موديل الذكاء الاصطناعي
print("Loading Whisper Model... please wait.")
model = whisper.load_model("tiny")

def download_audio(url):
    file_name = f"audio_{int(time.time())}"
    ydl_opts = {
        'format': 'bestaudio/best',
        'outtmpl': file_name,
        'postprocessors': [{
            'key': 'FFmpegExtractAudio',
            'preferredcodec': 'mp3',
            'preferredquality': '128',
        }],
        'quiet': True,
    }
    with yt_dlp.YoutubeDL(ydl_opts) as ydl:
        ydl.download([url])
    return f"{file_name}.mp3"

# رسالة الترحيب عند إرسال /start
@bot.message_handler(commands=['start'])
def send_welcome(message):
    welcome_text = (
        f"🤖 أهلاً بك في بوت ترجمة الفيديوهات!\n\n"
        f"✅ وظيفتي: تحويل صوت فيديوهات اليوتيوب إلى نص وترجمتها فوراً.\n"
        f"🛠️ تم تطوير هذا البوت بواسطة المبدع: **{Diablo}**\n\n"
        f"📱 تابع الصانع على إنستغرام:\n{https://www.instagram.com/of65i/}\n\n"
        f"فقط أرسل لي رابط يوتيوب الآن وسأبدأ بالعمل! 👇"
    )
    bot.reply_to(message, welcome_text, parse_mode="Markdown")

# معالجة الروابط
@bot.message_handler(func=lambda message: True)
def handle_message(message):
    url = message.text
    if "youtube.com" in url or "youtu.be" in url:
        status = bot.reply_to(message, "⏳ جاري المعالجة.. لا تقلق، اللابتوب سليم والترجمة قادمة!")
        audio_path = None
        try:
            audio_path = download_audio(url)
            result = model.transcribe(audio_path, task="translate")
            bot.edit_message_text(f"📝 الترجمة المكتملة:\n\n{result['text']}", message.chat.id, status.message_id)
        except Exception as e:
            bot.edit_message_text(f"❌ حدث خطأ أثناء المعالجة: {str(e)}", message.chat.id, status.message_id)
        finally:
            if audio_path and os.path.exists(audio_path):
                os.remove(audio_path)
    else:
        bot.reply_to(message, "⚠️ من فضلك أرسل رابط يوتيوب صحيح.")

# نظام التشغيل المستمر لتفادي الـ Timeout
print(f"Bot started by {Diablo}!")
while True:
    try:
        bot.infinity_polling(timeout=90, long_polling_timeout=90)
    except Exception as e:
        print(f"Error: {e}. Restarting in 5 seconds...")
        time.sleep(5)
