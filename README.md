# Smart Expense Tracker AI 💰🤖

AI yordamida shaxsiy xarajatlarni boshqarish va tahlil qilish uchun yaratilgan aqlli moliyaviy yordamchi.

Loyiha foydalanuvchiga xarajatlarini kuzatish, kategoriyalarga ajratish, statistikalarni ko'rish va AI yordamida moliyaviy tavsiyalar olish imkonini beradi.

---

## 🚀 Features

### 💳 Expense Management

* Xarajat qo'shish
* Xarajatlarni tahrirlash va o'chirish
* Kategoriyalar bo'yicha ajratish
* Sana bo'yicha filtrlash

### 🤖 AI Financial Assistant

* Oddiy matndan xarajatni tushunish

Misol:

```
Bugun taksiga 50000 so'm sarfladim
```

AI avtomatik:

```
Category: Transport
Amount: 50000
```

* Xarajatlar tahlili
* Tejash bo'yicha tavsiyalar

### 📊 Analytics Dashboard

* Umumiy xarajatlar
* Kategoriya statistikasi
* Grafiklar
* Oylik hisobotlar

### 📱 Telegram Bot Integration

* Telegram orqali xarajat qo'shish
* Tezkor balans tekshirish
* Bildirishnomalar

---

## 🛠 Tech Stack

### Backend

* Python
* FastAPI
* PostgreSQL
* SQLAlchemy
* Pydantic

### AI

* OpenAI API / Local LLM
* Natural Language Processing

### Frontend

* React
* TypeScript
* Tailwind CSS

### Additional Tools

* Docker
* Redis
* GitHub Actions

---

## 📂 Project Structure

```
smart-expense-tracker/

├── backend/
│   ├── app/
│   │   ├── models/
│   │   ├── routes/
│   │   ├── services/
│   │   ├── ai/
│   │   └── main.py
│   │
│   └── requirements.txt
│
├── frontend/
│
├── docker-compose.yml
├── README.md
└── .gitignore
```

---

## ⚙️ Installation

### Clone repository

```bash
git clone https://github.com/DilshodZokirov/smart-expense-tracker.git

cd smart-expense-tracker
```

---

## Backend setup

Virtual environment yaratish:

```bash
python -m venv venv
```

Activate:

Windows:

```bash
venv\Scripts\activate
```

Linux/macOS:

```bash
source venv/bin/activate
```

Dependencies:

```bash
pip install -r requirements.txt
```

Run server:

```bash
uvicorn app.main:app --reload
```

Server:

```
http://localhost:8000
```

---

## Environment Variables

`.env` fayl yarating:

```env
DATABASE_URL=postgresql://user:password@localhost/expense_db

OPENAI_API_KEY=your_api_key

SECRET_KEY=your_secret_key
```

---

## 🗺 Roadmap

* [ ] Project initialization
* [ ] User authentication
* [ ] Expense CRUD
* [ ] PostgreSQL integration
* [ ] Dashboard
* [ ] AI expense recognition
* [ ] Telegram bot
* [ ] Docker deployment
* [ ] Cloud deployment

---

## 🤝 Contribution

Contribution qilishni xohlasangiz:

1. Repository fork qiling
2. Yangi branch yarating

```bash
git checkout -b feature/new-feature
```

3. O'zgarishlarni commit qiling

```bash
git commit -m "Add new feature"
```

4. Pull request yuboring

---

## 📄 License

MIT License

---

## 👨‍💻 Author

Created by **Dilshod Zokirov**

GitHub:

```
https://github.com/DilshodZokirov
```
