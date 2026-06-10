# 📦 StockMaster – Inventory & Stock Management System

A complete, production-ready inventory management system built with **Python**, **Streamlit**, **SQLAlchemy**, and **SQLite**.

---

## 🚀 Features

| Module | Description |
|--------|-------------|
| 🔐 Auth | Login, password hashing (PBKDF2), role-based access (Admin/User) |
| 📊 Dashboard | KPI cards, Plotly charts, low-stock alerts |
| 📦 Materials | Full CRUD with search, filter, category management |
| 🔄 Transactions | Purchase/Sale/Adjustment with live stock validation |
| 📊 Stock Balance | Real-time stock ledger with export |
| 📑 Reports | Stock, Purchase, Sales, Transaction reports with filters |
| 📤 Excel Upload | Bulk import materials & transactions with validation |
| 👥 Users | User management (Admin only) |
| 📋 Audit Logs | Complete action trail with export |

---

## 📁 Project Structure

```
inventory_app/
├── app.py                  # Main entry point & sidebar navigation
├── database/
│   ├── __init__.py
│   ├── models.py           # SQLAlchemy ORM models
│   └── db.py               # DB engine, session, init & seed
├── pages/
│   ├── __init__.py
│   ├── dashboard.py        # KPI + Plotly charts
│   ├── materials.py        # Material CRUD
│   ├── transactions.py     # Transaction CRUD + live stock
│   ├── stock.py            # Stock balance view
│   ├── reports.py          # All report types
│   ├── uploads.py          # Excel bulk import
│   ├── users.py            # User management
│   └── audit.py            # Audit log viewer
├── auth/
│   ├── __init__.py
│   ├── login.py            # Auth logic, password hashing, session
│   └── permissions.py      # RBAC permission definitions
├── utils/
│   ├── __init__.py
│   ├── audit.py            # Audit log writer
│   ├── stock_calculator.py # Stock formula engine
│   ├── excel_import.py     # Bulk import with validation
│   └── excel_export.py     # Excel/CSV export for all reports
├── .streamlit/
│   └── config.toml         # Streamlit theme config
├── requirements.txt
├── .env.example
├── .gitignore
└── README.md
```

---

## ⚙️ Quick Start

### 1. Clone / Download
```bash
git clone https://github.com/yourname/stockmaster.git
cd stockmaster/inventory_app
```

### 2. Create Virtual Environment
```bash
python -m venv venv
# Windows:
venv\Scripts\activate
# Mac/Linux:
source venv/bin/activate
```

### 3. Install Dependencies
```bash
pip install -r requirements.txt
```

### 4. Configure Environment (optional)
```bash
cp .env.example .env
# Edit .env to set DATABASE_URL and SECRET_KEY
```

### 5. Run
```bash
streamlit run app.py
```

Open **http://localhost:8501** in your browser.

---

## 🔑 Default Login

| Username | Password | Role |
|----------|----------|------|
| `admin` | `admin123` | Admin |

> ⚠️ Change the default password immediately after first login.

---

## 📊 Stock Formula

```
Current Stock = Opening Stock + Purchase Qty – Sale Qty + Adjustment Qty
```

Stock is recalculated live from all transactions every time you view the ledger.

---

## 📤 Excel Import Format

### Materials Template
| Material Code | Material Name | Category | Unit | Opening Stock | Purchase Price | Selling Price | Reorder Level |
|---|---|---|---|---|---|---|---|

### Transactions Template
| Date | Material Code | Transaction Type | Quantity | Unit Price | Remarks |
|---|---|---|---|---|---|

Transaction Type must be: **Purchase**, **Sale**, or **Adjustment**

---

## 🔐 Role Permissions

| Feature | Admin | User |
|---------|-------|------|
| Dashboard | ✅ | ✅ |
| View Materials | ✅ | ✅ |
| Add/Edit/Delete Materials | ✅ | ❌ |
| Create Transactions | ✅ | ✅ |
| Delete Transactions | ✅ | ❌ |
| View Reports | ✅ | ✅ |
| Export Data | ✅ | ✅ |
| Upload Excel | ✅ | ❌ |
| Manage Users | ✅ | ❌ |
| View Audit Logs | ✅ | ❌ |

---

## 🗄️ Database Migration

### Switch to PostgreSQL
```bash
# Install driver
pip install psycopg2-binary

# Update .env
DATABASE_URL=postgresql://user:pass@localhost:5432/inventory_db
```

### Switch to MySQL
```bash
pip install mysqlclient

DATABASE_URL=mysql+mysqlclient://user:pass@localhost:3306/inventory_db
```

---

## ☁️ Deploy to Streamlit Cloud

1. Push to GitHub
2. Go to [share.streamlit.io](https://share.streamlit.io)
3. Connect your repo, set main file as `app.py`
4. Add secrets in **Settings → Secrets**:
   ```toml
   DATABASE_URL = "sqlite:///inventory.db"
   SECRET_KEY = "your-secret-key-here"
   ```
5. Deploy!

---

## 🛠️ Tech Stack

- **Frontend**: Streamlit 1.35+
- **ORM**: SQLAlchemy 2.0
- **Database**: SQLite (default) / PostgreSQL / MySQL
- **Charts**: Plotly
- **Excel**: Pandas + OpenPyXL
- **Security**: PBKDF2-HMAC-SHA256 password hashing

---

## 📄 License

MIT License – free for personal and commercial use.
