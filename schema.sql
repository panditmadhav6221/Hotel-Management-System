-- Hotel Management System Database Schema (PostgreSQL / Supabase)
-- Run this in: Supabase Dashboard > SQL Editor

-- ============================================
-- EXISTING TABLES
-- ============================================

CREATE TABLE IF NOT EXISTS register (
    id SERIAL PRIMARY KEY,
    fname VARCHAR(100),
    lname VARCHAR(100),
    contact VARCHAR(20),
    email VARCHAR(100) UNIQUE,
    securityQ VARCHAR(100),
    securityA VARCHAR(100),
    password VARCHAR(256),
    role VARCHAR(20) DEFAULT 'admin'
);

CREATE TABLE IF NOT EXISTS customer (
    Ref INTEGER PRIMARY KEY,
    Name VARCHAR(100),
    Mother VARCHAR(100),
    Gender VARCHAR(10),
    PostCode VARCHAR(20),
    Mobile VARCHAR(20),
    Email VARCHAR(100),
    Nationality VARCHAR(50),
    IdProof VARCHAR(50),
    IdNumber VARCHAR(50),
    Address VARCHAR(255)
);

CREATE TABLE IF NOT EXISTS details (
    floor VARCHAR(20),
    roomno VARCHAR(20) PRIMARY KEY,
    roomtype VARCHAR(50)
);

CREATE TABLE IF NOT EXISTS room (
    contact VARCHAR(20),
    checkin VARCHAR(20),
    checkout VARCHAR(20),
    roomtype VARCHAR(50),
    roomavailable VARCHAR(20),
    meal VARCHAR(50),
    noofdays VARCHAR(10)
);

-- ============================================
-- NEW TABLES
-- ============================================

-- Staff Management
CREATE TABLE IF NOT EXISTS staff (
    staff_id SERIAL PRIMARY KEY,
    name VARCHAR(100) NOT NULL,
    role VARCHAR(50) NOT NULL,
    phone VARCHAR(20),
    email VARCHAR(100),
    address VARCHAR(255),
    salary NUMERIC(10,2),
    joining_date DATE DEFAULT CURRENT_DATE,
    status VARCHAR(20) DEFAULT 'Active'
);

-- Payment Tracking
CREATE TABLE IF NOT EXISTS payments (
    payment_id SERIAL PRIMARY KEY,
    contact VARCHAR(20),
    customer_name VARCHAR(100),
    amount NUMERIC(10,2) NOT NULL,
    payment_method VARCHAR(30),
    payment_date TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    description VARCHAR(255),
    status VARCHAR(20) DEFAULT 'Paid'
);

-- Room Service Orders
CREATE TABLE IF NOT EXISTS room_service (
    order_id SERIAL PRIMARY KEY,
    contact VARCHAR(20),
    roomno VARCHAR(20),
    item_name VARCHAR(100),
    quantity INTEGER DEFAULT 1,
    price NUMERIC(10,2),
    order_time TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    status VARCHAR(20) DEFAULT 'Pending'
);

-- Check-in / Check-out Log
CREATE TABLE IF NOT EXISTS checkin_log (
    log_id SERIAL PRIMARY KEY,
    contact VARCHAR(20),
    customer_name VARCHAR(100),
    roomno VARCHAR(20),
    action VARCHAR(20),
    action_time TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- Feedback / Reviews
CREATE TABLE IF NOT EXISTS feedback (
    feedback_id SERIAL PRIMARY KEY,
    contact VARCHAR(20),
    customer_name VARCHAR(100),
    roomno VARCHAR(20),
    rating INTEGER CHECK (rating >= 1 AND rating <= 5),
    comment TEXT,
    feedback_date TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- Notifications Log
CREATE TABLE IF NOT EXISTS notifications (
    notification_id SERIAL PRIMARY KEY,
    contact VARCHAR(20),
    message TEXT,
    channel VARCHAR(20),
    sent_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    status VARCHAR(20) DEFAULT 'Sent'
);
