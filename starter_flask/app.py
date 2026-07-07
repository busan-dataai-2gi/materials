"""
나의 첫 웹 서비스 — Flask 스타터 (중2 DataAI 2기)

실행:  python app.py  →  브라우저에서 http://127.0.0.1:5000
종료:  터미널에서 Ctrl + C
"""
from flask import Flask, render_template

app = Flask(__name__)


@app.route("/")            # 주소창에 / 로 들어오면
def index():               # 이 함수가 실행되고
    message = "웹 서버가 살아있어요! 🎉"
    return render_template("index.html", message=message)   # 이 HTML을 보여준다


if __name__ == "__main__":
    app.run(debug=True)    # debug=True: 코드를 고치면 자동으로 새로고침됨
