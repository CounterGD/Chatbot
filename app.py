from flask import Flask, request, jsonify

app = Flask(__name__)

def chatbot_reply(user_msg):
    # Bot logic cơ bản
    if "hello" in user_msg.lower():
        return "Yo! Chào bro 😎🔥"
    elif "bye" in user_msg.lower():
        return "Ok cya 👋"
    else:
        return f"Bot nghe thấy: {user_msg}"

@app.route("/")
def home():
    return "🔥 Chatbot Gemini đang chạy trên Render 🔥"

@app.route("/chat", methods=["POST"])
def chat():
    data = request.get_json()
    user_msg = data.get("message", "")
    reply = chatbot_reply(user_msg)
    return jsonify({"reply": reply})

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8080)
