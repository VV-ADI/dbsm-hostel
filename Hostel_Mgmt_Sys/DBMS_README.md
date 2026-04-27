# DBMS README — Hostel Management System

## Database: `hostel_management`

### Tables (9)
| Table | Purpose |
|-------|---------|
| `users` | Students and admin accounts |
| `rooms` | Room catalog with block, floor, type, gender, rent |
| `room_allocations` | Student-to-room mapping (active/vacated) |
| `fees` | Fee records per student (room_rent, mess_fee, etc.) |
| `complaints` | Maintenance complaint tickets |
| `visitors` | Visitor registrations with gate passes |
| `leaves` | Leave applications |
| `mess_menu` | Weekly meal schedule |
| `mess_feedback` | Student meal ratings |
| `notices` | Admin announcements |

### Views (4)
| View | Purpose |
|------|---------|
| `room_occupancy_view` | Live occupancy + beds available per room |
| `student_room_view` | Student + active room + allocation joined |
| `fee_summary_view` | Aggregated paid/due/overdue per student |
| `complaint_stats_view` | Complaint counts by status and priority |

### Stored Procedures (2)
| Procedure | Status Codes |
|-----------|-------------|
| `sp_allocate_room` | 0=success, 1=already allocated, 2=no match, 3=all full, 4=DB error |
| `sp_process_fee_payment` | 0=success, 1=not found, 2=already paid, 3=invalid date |

### Triggers (4)
| Trigger | When | Effect |
|---------|------|--------|
| `before_allocation_insert` | BEFORE INSERT on room_allocations | Hard capacity check (SIGNAL error if full) |
| `after_allocation_insert`  | AFTER INSERT on room_allocations  | Increment current_occupancy; mark room occupied |
| `after_allocation_vacate`  | AFTER UPDATE on room_allocations  | Decrement occupancy; reset room to available |
| `before_fee_update`        | BEFORE UPDATE on fees             | Auto-apply 2%/week late fee on overdue status |

### Normalization (3NF)
- **1NF**: All columns atomic; no repeating groups across separate tables.
- **2NF**: Surrogate PKs used throughout (`allocation_id`, `fee_id`); no partial dependencies.
- **3NF**: No transitive dependencies. `department` is a plain string attribute of `users`. `monthly_rent` is a direct property of a room, not derived from `room_type`.

### Key Constraints
- Unique student email (`users.email`)
- Unique room number (`rooms.room_number`)
- One active room per student: `UNIQUE KEY uq_active_student (user_id, status)` in `room_allocations`
- Unique menu slot: `UNIQUE KEY uq_menu_slot (day_of_week, meal_type, week_start)`
- Unique gate pass number (`visitors.gate_pass_number`)
- `ON DELETE CASCADE` for student-owned records (fees, complaints, visitors, leaves, feedback)
- `ON DELETE SET NULL` for admin references (posted_by, allocated_by, reviewed_by)
