# Hotel Management System

A comprehensive desktop application built with Python Tkinter and Supabase PostgreSQL for managing hotel operations including bookings, customers, billing, staff, and analytics.

---

## Architecture

```
┌─────────────────────────────────────────────────────────┐
│                      main.py                            │
│                   (Entry Point)                         │
└──────────────────────┬──────────────────────────────────┘
                       │
                       ▼
┌─────────────────────────────────────────────────────────┐
│                    login.py                             │
│            Login / Register / Forgot Password           │
│              (Role: Admin / Staff)                      │
└──────────────────────┬──────────────────────────────────┘
                       │
                       ▼
┌─────────────────────────────────────────────────────────┐
│                    hotel.py                             │
│              Main Dashboard / Menu                      │
│         (Scrollable sidebar with 14 modules)            │
└──┬───┬───┬───┬───┬───┬───┬───┬───┬───┬───┬───┬───┬────┘
   │   │   │   │   │   │   │   │   │   │   │   │   │
   ▼   ▼   ▼   ▼   ▼   ▼   ▼   ▼   ▼   ▼   ▼   ▼   ▼
┌──┐┌──┐┌──┐┌──┐┌──┐┌──┐┌──┐┌──┐┌──┐┌──┐┌──┐┌──┐┌──┐┌──┐
│C ││R ││D ││CO││S ││P ││RS││CL││F ││R ││AN││N ││B ││CSV│
│  ││  ││  ││  ││  ││  ││  ││  ││  ││  ││  ││  ││  ││  │
└──┘└──┘└──┘└──┘└──┘└──┘└──┘└──┘└──┘└──┘└──┘└──┘└──┘└──┘

C   = Customer Management        (customer.py)
R   = Room Booking               (room.py)
D   = Room Details               (details.py)
CO  = Checkout                   (checkout.py)
S   = Staff Management           (staff.py)
P   = Payment Tracking           (payment.py)
RS  = Room Service Orders        (room_service.py)
CL  = Check-in/Check-out Log     (checkin_log.py)
F   = Feedback & Reviews         (feedback.py)
R   = Reports                    (report.py)
AN  = Revenue Analytics          (analytics.py)
N   = Notifications              (notifications.py)
B   = Backup & Restore           (backup_restore.py)
CSV = CSV Export                 (csv_export.py)
```

---

## Tech Stack

| Layer            | Technology                        |
|------------------|-----------------------------------|
| Language         | Python 3.x                        |
| GUI              | Tkinter + ttk                     |
| Database         | Supabase (PostgreSQL)             |
| DB Adapter       | psycopg2-binary                   |
| Charts           | matplotlib                        |
| Images           | Pillow (PIL)                      |
| Auth             | SHA-256 password hashing          |

---

## Project Structure

```
Hotel-Management-System/
│
├── main.py                 # Entry point - run this to start
├── config.py               # DB connection, pricing, image paths
├── schema.sql              # PostgreSQL schema (run in Supabase SQL Editor)
│
├── login.py                # Login, Register, Forgot Password
├── register.py             # User registration form
├── hotel.py                # Main dashboard with sidebar menu
│
├── customer.py             # Customer CRUD + search
├── room.py                 # Room booking + date pickers + billing
├── details.py              # Room type/floor management
├── checkout.py             # Checkout + final bill + invoice
│
├── staff.py                # Staff management (CRUD)
├── payment.py              # Payment tracking + history
├── room_service.py         # In-room service orders
├── checkin_log.py          # Check-in/check-out activity log
├── feedback.py             # Guest reviews + ratings (1-5)
│
├── report.py               # Statistics dashboard
├── analytics.py            # Revenue charts (matplotlib)
├── notifications.py        # Send notifications (email/SMS/in-app)
│
├── csv_export.py           # Export tables to CSV
├── backup_restore.py       # Full backup/restore via CSV
│
└── hotel management vs code.py  # Legacy console version (reference)
```

---

## Database Schema

```
┌──────────────┐     ┌──────────────┐     ┌──────────────┐
│   register   │     │   customer   │     │   details    │
├──────────────┤     ├──────────────┤     ├──────────────┤
│ id (PK)      │     │ Ref (PK)     │     │ floor        │
│ fname        │     │ Name         │     │ roomno (PK)  │
│ lname        │     │ Mother       │     │ roomtype     │
│ contact      │     │ Gender       │     └──────────────┘
│ email (UQ)   │     │ PostCode     │
│ securityQ    │     │ Mobile       │     ┌──────────────┐
│ securityA    │     │ Email        │     │    room      │
│ password     │     │ Nationality  │     ├──────────────┤
│ role         │     │ IdProof      │     │ contact      │
└──────────────┘     │ IdNumber     │     │ checkin      │
                     │ Address      │     │ checkout     │
┌──────────────┐     └──────────────┘     │ roomtype     │
│    staff     │                          │ roomavailable│
├──────────────┤     ┌──────────────┐     │ meal         │
│ staff_id (PK)│     │   payments   │     │ noofdays     │
│ name         │     ├──────────────┤     └──────────────┘
│ role         │     │ payment_id   │
│ phone        │     │ contact      │     ┌──────────────┐
│ email        │     │ customer_name│     │ checkin_log  │
│ address      │     │ amount       │     ├──────────────┤
│ salary       │     │ payment_method│    │ log_id (PK)  │
│ joining_date │     │ payment_date │     │ contact      │
│ status       │     │ description  │     │ customer_name│
└──────────────┘     │ status       │     │ roomno       │
                     └──────────────┘     │ action       │
┌──────────────┐                          │ action_time  │
│ room_service │     ┌──────────────┐     └──────────────┘
├──────────────┤     │  feedback    │
│ order_id (PK)│     ├──────────────┤     ┌──────────────┐
│ contact      │     │ feedback_id  │     │notifications │
│ roomno       │     │ contact      │     ├──────────────┤
│ item_name    │     │ customer_name│     │notification_id│
│ quantity     │     │ roomno       │     │ contact      │
│ price        │     │ rating (1-5) │     │ message      │
│ order_time   │     │ comment      │     │ channel      │
│ status       │     │ feedback_date│     │ sent_at      │
└──────────────┘     └──────────────┘     │ status       │
                                          └──────────────┘
```

---

## Setup Instructions

### 1. Install Dependencies
```bash
pip install psycopg2-binary matplotlib pillow
```

### 2. Set Up Supabase Database
1. Go to your **Supabase Dashboard** > **SQL Editor**
2. Paste the contents of `schema.sql`
3. Click **Run** to create all tables

### 3. Configure Database Connection
Edit `config.py` and update the connection string:
```python
SUPABASE_DB_URL = "postgresql://postgres:[YOUR-PASSWORD]@db.[YOUR-PROJECT-REF].supabase.co:5432/postgres"
```

### 4. Run the Application
```bash
python main.py
```

---

## Features

### Core Modules
- **Customer Management** - Add, update, delete, search customer records
- **Room Booking** - Book rooms with date pickers, auto-calculate bills
- **Room Details** - Manage room types, floors, room numbers
- **Checkout** - Process checkout with itemized bill + printable invoice

### Operations
- **Staff Management** - Employee records with roles and salaries
- **Payment Tracking** - Record payments (Cash/Card/UPI/Net Banking)
- **Room Service** - Place and track in-room orders
- **Check-in/Check-out Log** - Timestamped activity history

### Analytics & Reports
- **Statistics Dashboard** - Total customers, rooms, bookings, revenue
- **Revenue Analytics** - Bar charts and pie charts via matplotlib
- **Reports** - Booking summaries with refresh

### System
- **Notifications** - Quick templates for booking/payment reminders
- **CSV Export** - Export any table to CSV files
- **Backup & Restore** - Full database backup and CSV-based restore
- **Feedback System** - Guest ratings (1-5 stars) and comments
- **Role-based Login** - Admin and Staff roles with hashed passwords

---

## Pricing Config

Configured in `config.py`:

| Room Type | Breakfast | Lunch | Dinner |
|-----------|-----------|-------|--------|
| Luxury    | Rs.1500   | Rs.1100| Rs.1100|
| Duplex    | Rs.1200   | Rs.1100| Rs.1100|
| Single    | Rs.1100   | Rs.1100| Rs.1100|

Tax Rate: 10%
