-- ============================================================
-- schema.sql  — Hostel Management System
-- Run first. Creates all tables and indexes.
-- ============================================================

CREATE TABLE IF NOT EXISTS users (
    user_id          INT AUTO_INCREMENT PRIMARY KEY,
    full_name        VARCHAR(100) NOT NULL,
    email            VARCHAR(100) UNIQUE NOT NULL,
    password_hash    VARCHAR(255) NOT NULL,
    phone            VARCHAR(15),
    gender           ENUM('male','female','other') NOT NULL,
    role             ENUM('student','admin') DEFAULT 'student',
    department       VARCHAR(50),
    year_of_study    INT CHECK (year_of_study BETWEEN 1 AND 5),
    room_pref_type   ENUM('single','double','triple') DEFAULT 'double',
    id_proof_type    VARCHAR(50),
    id_proof_number  VARCHAR(50),
    emergency_contact VARCHAR(15),
    created_at       TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

CREATE TABLE IF NOT EXISTS rooms (
    room_id           INT AUTO_INCREMENT PRIMARY KEY,
    room_number       VARCHAR(10) UNIQUE NOT NULL,
    block             VARCHAR(10) NOT NULL,
    floor             INT NOT NULL,
    room_type         ENUM('single','double','triple') NOT NULL,
    gender_type       ENUM('male','female','mixed') NOT NULL,
    max_occupancy     INT NOT NULL,
    current_occupancy INT DEFAULT 0,
    monthly_rent      DECIMAL(8,2) NOT NULL,
    amenities         TEXT,
    status            ENUM('available','occupied','maintenance','reserved') DEFAULT 'available',
    created_at        TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

CREATE TABLE IF NOT EXISTS room_allocations (
    allocation_id  INT AUTO_INCREMENT PRIMARY KEY,
    user_id        INT NOT NULL,
    room_id        INT NOT NULL,
    allocated_at   TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    vacated_at     TIMESTAMP NULL,
    status         ENUM('active','vacated') DEFAULT 'active',
    allocated_by   INT,
    remarks        TEXT,
    UNIQUE KEY uq_active_student (user_id, status),
    FOREIGN KEY (user_id)      REFERENCES users(user_id) ON DELETE CASCADE,
    FOREIGN KEY (room_id)      REFERENCES rooms(room_id) ON DELETE CASCADE,
    FOREIGN KEY (allocated_by) REFERENCES users(user_id) ON DELETE SET NULL
);

CREATE TABLE IF NOT EXISTS fees (
    fee_id    INT AUTO_INCREMENT PRIMARY KEY,
    user_id   INT NOT NULL,
    fee_type  ENUM('room_rent','mess_fee','maintenance_fee','security_deposit') NOT NULL,
    amount    DECIMAL(8,2) NOT NULL,
    due_date  DATE NOT NULL,
    paid_date DATE NULL,
    late_fee  DECIMAL(8,2) DEFAULT 0.00,
    status    ENUM('pending','paid','overdue') DEFAULT 'pending',
    semester  INT,
    remarks   TEXT,
    FOREIGN KEY (user_id) REFERENCES users(user_id) ON DELETE CASCADE
);

CREATE TABLE IF NOT EXISTS complaints (
    complaint_id  INT AUTO_INCREMENT PRIMARY KEY,
    user_id       INT NOT NULL,
    room_id       INT,
    category      ENUM('electrical','plumbing','furniture','internet','cleanliness','other') NOT NULL,
    description   TEXT NOT NULL,
    priority      ENUM('low','medium','high','urgent') DEFAULT 'medium',
    status        ENUM('open','in_progress','resolved','closed') DEFAULT 'open',
    admin_remarks TEXT,
    raised_at     TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    updated_at    TIMESTAMP DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP,
    resolved_at   TIMESTAMP NULL,
    FOREIGN KEY (user_id) REFERENCES users(user_id) ON DELETE CASCADE,
    FOREIGN KEY (room_id) REFERENCES rooms(room_id) ON DELETE SET NULL
);

CREATE TABLE IF NOT EXISTS visitors (
    visitor_id       INT AUTO_INCREMENT PRIMARY KEY,
    user_id          INT NOT NULL,
    visitor_name     VARCHAR(100) NOT NULL,
    relation         VARCHAR(50) NOT NULL,
    id_proof_type    VARCHAR(50),
    id_proof_number  VARCHAR(50),
    purpose          TEXT,
    expected_arrival DATETIME NOT NULL,
    check_in_time    DATETIME NULL,
    check_out_time   DATETIME NULL,
    gate_pass_number VARCHAR(20) UNIQUE,
    status           ENUM('pending','approved','checked_in','checked_out','rejected') DEFAULT 'pending',
    admin_remarks    TEXT,
    registered_at    TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (user_id) REFERENCES users(user_id) ON DELETE CASCADE
);

CREATE TABLE IF NOT EXISTS leaves (
    leave_id          INT AUTO_INCREMENT PRIMARY KEY,
    user_id           INT NOT NULL,
    leave_type        ENUM('home','medical','outstation') NOT NULL,
    from_date         DATE NOT NULL,
    to_date           DATE NOT NULL,
    reason            TEXT NOT NULL,
    destination       VARCHAR(200),
    emergency_contact VARCHAR(15),
    status            ENUM('pending','approved','rejected') DEFAULT 'pending',
    admin_remarks     TEXT,
    applied_at        TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    reviewed_at       TIMESTAMP NULL,
    reviewed_by       INT,
    FOREIGN KEY (user_id)     REFERENCES users(user_id) ON DELETE CASCADE,
    FOREIGN KEY (reviewed_by) REFERENCES users(user_id) ON DELETE SET NULL
);

CREATE TABLE IF NOT EXISTS mess_menu (
    menu_id     INT AUTO_INCREMENT PRIMARY KEY,
    day_of_week ENUM('Monday','Tuesday','Wednesday','Thursday','Friday','Saturday','Sunday') NOT NULL,
    meal_type   ENUM('breakfast','lunch','snacks','dinner') NOT NULL,
    menu_items  TEXT NOT NULL,
    week_start  DATE NOT NULL,
    created_by  INT,
    created_at  TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    UNIQUE KEY uq_menu_slot (day_of_week, meal_type, week_start),
    FOREIGN KEY (created_by) REFERENCES users(user_id) ON DELETE SET NULL
);

CREATE TABLE IF NOT EXISTS mess_feedback (
    feedback_id   INT AUTO_INCREMENT PRIMARY KEY,
    user_id       INT NOT NULL,
    meal_type     ENUM('breakfast','lunch','snacks','dinner') NOT NULL,
    rating        INT CHECK (rating BETWEEN 1 AND 5),
    comment       TEXT,
    feedback_date DATE DEFAULT (CURRENT_DATE),
    FOREIGN KEY (user_id) REFERENCES users(user_id) ON DELETE CASCADE
);

CREATE TABLE IF NOT EXISTS notices (
    notice_id   INT AUTO_INCREMENT PRIMARY KEY,
    title       VARCHAR(200) NOT NULL,
    content     TEXT NOT NULL,
    priority    ENUM('normal','important','urgent') DEFAULT 'normal',
    posted_by   INT,
    expiry_date DATE,
    created_at  TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (posted_by) REFERENCES users(user_id) ON DELETE SET NULL
);

-- Indexes for performance
CREATE INDEX idx_users_email       ON users(email);
CREATE INDEX idx_users_gender      ON users(gender);
CREATE INDEX idx_rooms_block       ON rooms(block);
CREATE INDEX idx_rooms_type        ON rooms(room_type);
CREATE INDEX idx_rooms_status      ON rooms(status);
CREATE INDEX idx_alloc_user        ON room_allocations(user_id);
CREATE INDEX idx_alloc_status      ON room_allocations(status);
CREATE INDEX idx_fees_user         ON fees(user_id);
CREATE INDEX idx_fees_status       ON fees(status);
CREATE INDEX idx_complaints_user   ON complaints(user_id);
CREATE INDEX idx_complaints_status ON complaints(status);
CREATE INDEX idx_visitors_user     ON visitors(user_id);
CREATE INDEX idx_leaves_user       ON leaves(user_id);
CREATE INDEX idx_notices_expiry    ON notices(expiry_date);
