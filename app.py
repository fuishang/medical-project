from flask import Flask, request, jsonify, render_template
from flask_cors import CORS
import random

app = Flask(__name__)
CORS(app)

otp_code = ""

# 🔵 首頁（解決你現在 404 的問題）
@app.route("/")
def home():
    return render_template("index.html")  # 如果你沒有HTML，可以改成 return "OK"

# 取得 OTP
@app.route("/send_otp")
def send_otp():
    global otp_code

    otp_code = str(random.randint(1000, 9999))

    print("目前 OTP:", otp_code)

    return jsonify({
        "code": otp_code
    })

# 驗證 OTP
@app.route("/verify_otp", methods=["POST"])
def verify_otp():
    user_otp = request.json.get("otp")

    print("使用者輸入:", user_otp)
    print("正確 OTP:", otp_code)

    if user_otp == otp_code:
        return jsonify({
            "status": "success"
        })
    else:
        return jsonify({
            "status": "fail"
        })

if __name__ == "__main__":
    app.run(debug=True)