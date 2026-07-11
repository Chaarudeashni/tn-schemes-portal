# Tamil Nadu Government Schemes Portal

A full-stack Streamlit web portal where citizens can browse, search, and
check eligibility for Tamil Nadu Government welfare schemes, plus an
Administrator panel to manage all scheme data.

## ✨ Features

- **Landing page** with Applicant / Admin entry points and a language switch (English/Tamil)
- **Applicant Portal** — Home dashboard, Search, Eligibility Checker, AI Assistant, About, Contact
- **Admin Portal** — bcrypt-secured login, statistics dashboard, full CRUD for schemes, Excel import/export, Plotly analytics
- **Rule-based Eligibility Checker** — age, gender, occupation, income, community, disability, marital status, district
- **AI Assistant** — FAQ-first lookup, falls back to Google Gemini for anything not covered
- **Multilingual UI** — English & Tamil via Deep Translator
- **Bonus features** — Dark/Light mode, bookmarking, PDF export of scheme details, recently viewed, notification banner, district filtering

## 📁 Project Structure

```
TamilNaduGovtSchemes/
├── app.py                    # Entry point — run this with streamlit
├── requirements.txt
├── assets/                   # logo.png, banner.png, favicon.png
├── database/
│   ├── create_db.py          # Run once to build schemes.db
│   ├── db.py                 # All SQL access (parameterized queries)
│   └── schemes.db            # SQLite database (generated)
├── data/
│   ├── sample_schemes.xlsx   # Downloadable import template
│   └── categories.csv
├── modules/                  # One file per page (UI layer)
├── services/                 # Search, eligibility, AI, translation logic
├── utils/                    # Excel + PDF + session-state helpers
└── styles/
    └── style.css              # Government blue/white/grey theme
```

## 🚀 Getting Started

```bash
# 1. Install dependencies
pip install -r requirements.txt

# 2. Create the database (creates schemes.db with a default admin + sample schemes)
python database/create_db.py

# 3. Run the app
streamlit run app.py
```

The app opens at `http://localhost:8501`.

### Default Admin Login
- **Username:** `admin`
- **Password:** `Admin@123`

> Change this password directly in the `admins` table (or add a new admin
> row with a bcrypt hash) before using this in a real deployment.

## 🤖 AI Assistant Setup (optional)

The AI Assistant works out of the box using the built-in FAQ table. To
enable full Gemini-powered answers for questions outside the FAQ, add
your API key to Streamlit secrets:

Create `.streamlit/secrets.toml`:
```toml
GEMINI_API_KEY = "your-gemini-api-key-here"
```

Without a key configured, the assistant still answers FAQ questions and
shows a friendly message for anything else — it will not crash.

## 🔐 Security Notes

- All SQL queries are parameterized (no string-built SQL anywhere).
- Admin passwords are hashed with **bcrypt** — never stored in plaintext.
- Form inputs are validated before being written to the database.

## 📊 Tech Stack

Streamlit · SQLite · pandas · openpyxl / xlsxwriter · streamlit-option-menu ·
Plotly · Google Gemini (google-generativeai) · Deep Translator · fpdf2 · Pillow

## 📝 License

Built for educational/demonstration purposes only. Not an official
Government of Tamil Nadu product.
