# Flask 스타터 키트

이 폴더를 통째로 복사해서 새 프로젝트를 시작하세요.

## 폴더 구조 (이 구조는 Flask의 약속이라 이름을 바꾸면 안 돼요)

```
starter_flask/
├── app.py            ← 서버 (파이썬) : 데이터를 가져오고 가공하는 곳
├── requirements.txt  ← 필요한 라이브러리 목록
├── templates/        ← 화면 (HTML) : 사용자에게 보여줄 페이지
│   └── index.html
└── static/           ← 꾸미기 (CSS·이미지·JS)
    └── style.css
```

## 실행하기

```
pip install -r requirements.txt   (처음 한 번만)
python app.py
```

브라우저에서 http://127.0.0.1:5000 접속. 종료는 터미널에서 `Ctrl + C`.

## 자주 나는 오류

| 증상 | 해결 |
|---|---|
| `'python'은(는) 내부 또는 외부 명령...` | Python 설치 시 "Add to PATH" 체크 안 함 → 재설치 또는 py 명령 사용 |
| `ModuleNotFoundError: No module named 'flask'` | `pip install flask` 실행 |
| `Address already in use` / 포트 오류 | 이미 켜져 있는 서버(다른 터미널)를 Ctrl+C로 끄기 |
| `TemplateNotFound: index.html` | HTML 파일이 `templates` 폴더 안에 있는지, 파일명이 맞는지 확인 |
| 페이지가 안 바뀜 | 브라우저 새로고침(Ctrl+F5). 그래도 안 되면 서버 껐다 켜기 |
