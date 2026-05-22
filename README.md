# CorrectCheck

**Matematik masalalarni avtomatik tekshiruvchi tizim**

CorrectCheck — talabalar va o'qituvchilar uchun mo'ljallangan matematik yechimlarni avtomatik tekshirish tizimi. Tizim kiritilgan yechimlarni bosqichma-bosqich tahlil qiladi, xato qilingan qadamni aniqlaydi va to'g'ri natijani ko'rsatadi.

## Texnologiyalar

- **Backend:** Django
- **Frontend:** Django Templates + Bootstrap 5
- **Matematik engine:** SymPy
- **Formula render:** MathJax
- **Grafiklar:** Chart.js
- **Database:** SQLite
- **Deploy:** Railway / Render

## Asosiy funksiyalar

1. Algebraik ifodalarni tekshirish
2. Tenglamalar yechimini tekshirish
3. Hosila (derivativ) tekshiruvi
4. Integral tekshiruvi
5. Bosqichma-bosqich yechimni analiz qilish
6. Xato qilingan qadamni aniqlash
7. Ifodalarni soddalashtirish
8. Funksiyalar grafigini chizish
9. Differensial tenglamalar (bazaviy)
10. Matematik tavsiyalar

## O'rnatish

```bash
# Virtual environment yaratish
python -m venv venv
source venv/bin/activate  # Linux/Mac
venv\Scripts\activate     # Windows

# Kutubxonalarni o'rnatish
pip install -r requirements.txt

# Migratsiya
python manage.py migrate

# Serverni ishga tushirish
python manage.py runserver
```

## Deploy (Railway)

1. GitHub repository yarating va kodni push qiling
2. Railway.app da yangi project yarating
3. GitHub reponi ulang
4. Environment variables qo'shing:
   - `SECRET_KEY` — xavfsiz kalitni generatsiya qiling
   - `DEBUG` — `False`
   - `ALLOWED_HOSTS` — `*.railway.app`

## Loyiha strukturasi

```
CorrectCheck/
├── config/              # Django project konfiguratsiyasi
│   ├── settings.py
│   ├── urls.py
│   └── wsgi.py
├── checker/             # Asosiy app
│   ├── models.py        # Tekshiruv tarixi modeli
│   ├── views.py         # View funksiyalar
│   ├── services.py      # Matematik engine (SymPy)
│   ├── urls.py          # URL routing
│   └── admin.py         # Admin panel
├── templates/           # HTML shablonlar
│   ├── base.html
│   └── checker/
├── static/              # CSS, JS, images
│   └── css/style.css
├── requirements.txt
├── Procfile
├── railway.json
└── manage.py
```

## Foydalanish

- **Tekshirish:** Matematik ifodani va javobingizni kiriting
- **Soddalashtirish:** Ifodani kiriting — tizim uni soddalashtiradi
- **Hosila:** f(x) va f'(x) ni kiriting — tizim tekshiradi
- **Integral:** f(x) va integralni kiriting — tizim tekshiradi
- **Tenglama:** Tenglamani va yechimlarni kiriting
- **Grafik:** Funksiyani kiriting — grafik chiziladi

## Ifoda formati

- `x**2` — x kvadrat
- `sqrt(x)` — ildiz
- `sin(x), cos(x), tan(x)` — trigonometrik funksiyalar
- `exp(x)` — e^x
- `log(x)` — natural logarifm
- Tenglama: `x**2 - 4 = 0`
