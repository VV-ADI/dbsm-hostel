# Student Hostel Management System

A full-stack **Student Hostel Management System** built with **Flask**, **Jinja2**, **MySQL**, and **custom CSS**.

## Features

### Student Portal
- 🔐 Secure registration & login (PBKDF2-SHA256 hashed passwords)
- 🛏️ Auto room allocation on registration based on gender + preference
- 💳 Fee tracking with payment history and overdue indicators
- 🔧 Raise and track maintenance complaints with priority levels
- 👥 Register expected visitors with auto-generated gate passes
- 📅 Apply for leave (home / medical / outstation)
- 🍽️ View weekly mess menu and submit feedback with star ratings
- 📢 View active hostel notices and announcements

### Admin / Warden Portal
- 📊 Dashboard with live stats (students, rooms, complaints, leaves, fees)
- 👨‍🎓 Manage students and manually reassign rooms
- 💳 Process fee payments (AJAX) with automatic late fee calculation
- 🔧 Update complaint statuses with inline AJAX actions
- 👥 Approve/reject/check-in/check-out visitors
- 📅 Approve or reject student leave applications with remarks
- 📢 Post and delete hostel notices with priority and expiry dates
- 🍽️ Update daily mess menu items

## Tech Stack
| Layer | Technology |
|-------|------------|
| Backend | Flask (Python) |
| Database | MySQL 8+ |
| ORM | Raw SQL with mysql-connector-python (connection pool) |
| Frontend | Jinja2 + Vanilla CSS (Dark glassmorphic design) |
| Auth | Werkzeug PBKDF2-SHA256 |

## Project Structure
```
Hostel_Mgmt_Sys/
├── app.py              # Flask app factory + --init-db CLI
├── config.py           # MySQL credentials, hostel constants
├── requirements.txt
├── database/
│   ├── schema.sql      # Tables + indexes
│   ├── views.sql       # 4 SQL views
│   ├── procedures.sql  # sp_allocate_room, sp_process_fee_payment
│   ├── triggers.sql    # 4 triggers (capacity, occupancy, late fee)
│   ├── seed_rooms.sql  # 44 rooms: Block A (male), Block B (female)
│   ├── seed_admin.sql  # Default admin user
│   └── seed.sql        # Mess menu + 6 notice samples
├── models/             # DB access layer (execute_query, call_procedure)
├── routes/             # Flask blueprints (auth, dashboard, rooms, fees, ...)
├── static/style.css    # Full dark glassmorphic design system
└── templates/          # Jinja2 templates with base.html inheritance
```

## Quick Start

### 1. Prerequisites
- Python 3.9+
- MySQL 8.0+

### 2. Install dependencies
```bash
pip install -r requirements.txt
```

### 3. Configure MySQL
Edit `config.py` and set your MySQL password:
```python
MYSQL_PASSWORD = 'your_actual_password'
```

### 4. Initialize the database
```bash
cd Hostel_Mgmt_Sys
python app.py --init-db
```

### 5. Run the app
```bash
python app.py
```

Access at: **http://127.0.0.1:5000**

## Default Credentials

| Role | Email | Password |
|------|-------|----------|
| Admin / Warden | admin@hostel.com | admin123 |

> **Note**: The admin password hash in `seed_admin.sql` must match `admin123`. 
> If login fails, generate a fresh hash and update `seed_admin.sql`:
> ```python
> from werkzeug.security import generate_password_hash
> print(generate_password_hash('admin123'))
> ```

## Key URLs

| Page | URL |
|------|-----|
| Login | http://127.0.0.1:5000/login |
| Register | http://127.0.0.1:5000/register |
| Dashboard | http://127.0.0.1:5000/dashboard |
| My Room | http://127.0.0.1:5000/my-room |
| Fees | http://127.0.0.1:5000/fees |
| Complaints | http://127.0.0.1:5000/complaints |
| Visitors | http://127.0.0.1:5000/visitors |
| Leave | http://127.0.0.1:5000/leaves |
| Mess Menu | http://127.0.0.1:5000/mess |
| Notices | http://127.0.0.1:5000/notices |
