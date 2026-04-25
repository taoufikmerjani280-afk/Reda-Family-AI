import os
from flask import Flask, render_template, request, jsonify
import requests

# تحديد المسار الجذري بدقة بناءً على بنية ملفاتك في الهاتف
# هذا يحل مشكلة Pydroid 3 بشكل نهائي
BASE_DIR = "/storage/emulated/0/MyAI_Project"
TEMPLATE_DIR = os.path.join(BASE_DIR, "templates")

# إخبار Flask بالمسار الدقيق للقوالب
app = Flask(__name__, template_folder=TEMPLATE_DIR)

# مفتاح API الخاص بك من منصة Groq
API_KEY = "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"
URL = "https://api.groq.com/openai/v1/chat/completions"

# ذاكرة المحادثة (لكي يتذكر الذكاء الاصطناعي سياق الحوار)
chat_history = [
    {"role": "system", "content": "أنت المساعد الذكي الخاص بعائلة رضى. أجب دائماً باللغة العربية، بأسلوب علمي، دقيق، ومرح."}
]

def ask_llama(user_input):
    # إضافة رسالة المستخدم للذاكرة
    chat_history.append({"role": "user", "content": user_input})
    
    headers = {
        "Authorization": f"Bearer {API_KEY}",
        "Content-Type": "application/json"
    }
    
    data = {
        "model": "llama-3.3-70b-versatile",
        "messages": chat_history
    }
    
    try:
        response = requests.post(URL, headers=headers, json=data)
        response.raise_for_status() # التحقق من نجاح الاتصال بالسيرفر
        
        ai_reply = response.json()['choices'][0]['message']['content']
        # إضافة رد الذكاء الاصطناعي للذاكرة
        chat_history.append({"role": "assistant", "content": ai_reply})
        return ai_reply
        
    except Exception as e:
        return f"حدث خطأ في الاتصال: {e}"

@app.route('/')
def home():
    # الآن سيجد Flask هذا الملف بسهولة
    return render_template('index.html')

@app.route('/ask', methods=['POST'])
def ask():
    user_message = request.json.get("message")
    ai_response = ask_llama(user_message)
    return jsonify({"reply": ai_response})

if __name__ == '__main__':
    # تشغيل الخادم المحلي
    app.run(host='0.0.0.0', port=5000, debug=True)
