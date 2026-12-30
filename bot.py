import os
import requests
from flask import Flask, request

app = Flask(__name__)
TOKEN = os.environ.get("BOT_TOKEN")

LESSONS = {
    "الجملة الاسمية": """الجملة الاسمية

هي الجملة التي تبدأ باسم، وتتكون من المبتدأ والخبر، ولا يكتمل معناها إلا بوجودهما معاً.

المبتدأ: هو الاسم الذي تبدأ به الجملة، ويكون مرفوعاً، وهو الذي نتحدث عنه.
الخبر: هو الجزء الذي يتمم معنى الجملة ويخبر عن المبتدأ.

أنواع الخبر:
- خبر مفرد: ما ليس جملة ولا شبه جملة، ويكون مرفوعاً.
- خبر جملة اسمية: جملة اسمية تقع خبراً، وتكون في محل رفع.
- خبر جملة فعلية: جملة فعلية تقع خبراً، وتكون في محل رفع.
- خبر شبه جملة: ظرف أو جار ومجرور يقع خبراً، ويكون في محل رفع.

الأصل أن يتقدم المبتدأ ويتأخر الخبر، ويجوز تقديم الخبر إذا لم يحدث لبس في المعنى.""",

    "الأسماء الخمسة": """الأسماء الخمسة

هي: أبو، أخو، حمو، فو، ذو.

تُرفع بالواو، وتُنصب بالألف، وتُجر بالياء، بدلاً من الحركات الأصلية.

شروط إعرابها بالحروف:
- أن تكون مفردة.
- أن تكون مكبرة لا مصغرة.
- أن تكون مضافة.
- أن تكون إضافتها لغير ياء المتكلم.
- أن يكون لفظ فو بغير الميم، وأن يكون ذو بمعنى صاحب.

إذا اختل شرط من هذه الشروط أُعربت بالحركات الظاهرة أو المقدرة حسب حالتها."""
}

def send(chat_id, text):
    requests.post(
        f"https://api.telegram.org/bot{TOKEN}/sendMessage",
        json={"chat_id": chat_id, "text": text},
        timeout=10
    )

@app.route("/")
def home():
    return "Bot is running"

@app.route("/set_webhook")
def set_webhook():
    url = request.host_url.rstrip("/") + "/webhook"
    r = requests.get(
        f"https://api.telegram.org/bot{TOKEN}/setWebhook",
        params={"url": url},
        timeout=10
    )
    return r.text

@app.route("/webhook", methods=["POST"])
def webhook():
    data = request.get_json(silent=True) or {}
    msg = data.get("message", {})
    chat_id = msg.get("chat", {}).get("id")
    text = (msg.get("text") or "").strip()
    if not chat_id:
        return "ok"

    if text in ["/start", "ابدأ"]:
        send(chat_id, "أهلاً بيك في بوت العربي لتانية بكالوريا.\nابعت اسم الدرس:\n- الجملة الاسمية\n- الأسماء الخمسة")
    elif text in LESSONS:
        send(chat_id, LESSONS[text])
    else:
        send(chat_id, "الدرس ده لسه مش موجود.\nابعت: الجملة الاسمية أو الأسماء الخمسة")
    return "ok"

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=int(os.environ.get("PORT", 10000)))
