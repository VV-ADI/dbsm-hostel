-- ============================================================
-- views.sql  — Hostel Management System
-- Run after schema.sql
-- ============================================================

CREATE OR REPLACE VIEW room_occupancy_view AS
SELECT
    r.room_id,
    r.room_number,
    r.block,
    r.floor,
    r.room_type,
    r.gender_type,
    r.max_occupancy,
    r.monthly_rent,
    r.amenities,
    r.status,
    COUNT(CASE WHEN ra.status = 'active' THEN 1 END) AS current_occupancy,
    r.max_occupancy - COUNT(CASE WHEN ra.status = 'active' THEN 1 END) AS beds_available
FROM rooms r
LEFT JOIN room_allocations ra ON r.room_id = ra.room_id
GROUP BY r.room_id, r.room_number, r.block, r.floor, r.room_type,
         r.gender_type, r.max_occupancy, r.monthly_rent, r.amenities, r.status;

CREATE OR REPLACE VIEW student_room_view AS
SELECT
    u.user_id,
    u.full_name,
    u.email,
    u.gender,
    u.department,
    u.year_of_study,
    u.phone,
    u.emergency_contact,
    r.room_number,
    r.block,
    r.floor,
    r.room_type,
    r.monthly_rent,
    r.amenities,
    r.gender_type,
    ra.allocated_at,
    ra.allocation_id
FROM users u
JOIN room_allocations ra ON u.user_id = ra.user_id AND ra.status = 'active'
JOIN rooms r ON ra.room_id = r.room_id;

CREATE OR REPLACE VIEW fee_summary_view AS
SELECT
    u.user_id,
    u.full_name,
    u.email,
    COALESCE(SUM(f.amount + f.late_fee), 0)                                          AS total_due,
    COALESCE(SUM(CASE WHEN f.status = 'paid' THEN f.amount ELSE 0 END), 0)           AS total_paid,
    COALESCE(SUM(CASE WHEN f.status IN ('pending','overdue') THEN f.amount + f.late_fee ELSE 0 END), 0) AS balance_due,
    COUNT(CASE WHEN f.status = 'overdue' THEN 1 END)                                 AS overdue_count
FROM users u
LEFT JOIN fees f ON u.user_id = f.user_id
WHERE u.role = 'student'
GROUP BY u.user_id, u.full_name, u.email;

CREATE OR REPLACE VIEW complaint_stats_view AS
SELECT
    status,
    priority,
    COUNT(*) AS complaint_count
FROM complaints
GROUP BY status, priority;
