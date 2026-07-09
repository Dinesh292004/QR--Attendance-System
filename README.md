# QR Code-Based Attendance System

A full-stack web application for college attendance management using QR codes, with role-based access for Students, Professors, and Admins.

---

## Features

- **Role-based login** — Student / Professor / Admin
- **QR Code generation** — Time-limited (configurable expiry)
- **GPS verification** — Student must be within campus radius
- **Anti-proxy** — One scan per device per session
- **Email & SMS alerts** — Low attendance notifications via SendGrid / Fast2SMS
- **Admin dashboard** — Full attendance reports, user management
- **Professor dashboard** — Generate QR, view session records, send alerts
- **Student dashboard** — View attendance % per subject

---

## Tech Stack

| Layer | Technology |
|---|---|
| Backend | Python 3.11, Flask, SQLAlchemy, JWT |
| Database | PostgreSQL (SQLite for dev) |
| Frontend | React 18, Vite, Tailwind CSS |
| Email | Flask-Mail (Gmail SMTP / SendGrid) |
| SMS | Fast2SMS API (India) |
| Deploy | Docker + Docker Compose |

---

## Quick Start

### 1. Clone and setup backend

```bash
cd backend
python -m venv venv
source venv/bin/activate       # Windows: venv\Scripts\activate
pip install -r requirements.txt
cp .env.example .env           # Fill in your credentials
python run.py
```

### 2. Setup frontend

```bash
cd frontend
npm install
npm run dev
```

### 3. Or use Docker

```bash
docker-compose up --build
```

---

## Environment Variables (backend/.env)

```
SECRET_KEY=your-secret-key
JWT_SECRET_KEY=your-jwt-secret
DATABASE_URL=sqlite:///attendance_dev.db
MAIL_SERVER=smtp.gmail.com
MAIL_PORT=587
MAIL_USERNAME=your@gmail.com
MAIL_PASSWORD=your-app-password
MAIL_DEFAULT_SENDER=your@gmail.com
FAST2SMS_API_KEY=your-api-key
```

---

## API Endpoints

### Auth
| Method | Endpoint | Description |
|---|---|---|
| POST | /api/auth/register | Register user |
| POST | /api/auth/login | Login |
| GET | /api/auth/me | Get current user |

### Student
| Method | Endpoint | Description |
|---|---|---|
| POST | /api/student/scan | Mark attendance via QR token |
| GET | /api/student/attendance | View own attendance |

### Professor
| Method | Endpoint | Description |
|---|---|---|
| GET/POST | /api/professor/subjects | Manage subjects |
| POST | /api/professor/generate-qr | Generate QR session |
| GET | /api/professor/sessions | View sessions |
| GET | /api/professor/sessions/:id/attendance | Session attendees |
| POST | /api/professor/send-alerts | Send low-attendance alerts |

### Admin
| Method | Endpoint | Description |
|---|---|---|
| GET | /api/admin/stats | Platform stats |
| GET | /api/admin/users | All users |
| DELETE | /api/admin/users/:id | Delete user |
| GET | /api/admin/attendance-report | Full report |
| POST | /api/admin/send-bulk-alerts | Alert all low-attendance students |

---

## Creating an Admin User

After starting the backend, open a Python shell:

```python
from app import create_app, db
from app.models.models import User

app = create_app()
with app.app_context():
    admin = User(name="Admin", email="admin@college.edu", role="admin")
    admin.set_password("adminpassword")
    db.session.add(admin)
    db.session.commit()
    print("Admin created!")
```

---

## Project Structure

```
qr-attendance/
├── backend/
│   ├── app/
│   │   ├── models/       # SQLAlchemy models
│   │   ├── routes/       # auth, student, professor, admin
│   │   ├── services/     # qr_service, alert_service
│   │   └── utils/        # decorators (role_required)
│   ├── config/           # dev / prod / test configs
│   ├── run.py
│   └── requirements.txt
├── frontend/
│   └── src/
│       ├── pages/        # Login, Register, 3 dashboards
│       ├── context/      # AuthContext
│       ├── components/   # ProtectedRoute
│       └── services/     # api.js (axios)
└── docker-compose.yml
```
