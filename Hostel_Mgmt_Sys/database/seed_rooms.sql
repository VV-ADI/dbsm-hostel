-- ============================================================
-- seed_rooms.sql  — 40+ rooms across Block A (male) and Block B (female)
-- ============================================================

-- Block A — Male (Floors 1-4)
-- Floor 1: Single rooms (A-101 to A-105)
INSERT INTO rooms (room_number, block, floor, room_type, gender_type, max_occupancy, monthly_rent, amenities, status) VALUES
('A-101','A',1,'single','male',1,3000.00,'WiFi, AC, Study Table','available'),
('A-102','A',1,'single','male',1,3000.00,'WiFi, AC, Study Table','available'),
('A-103','A',1,'single','male',1,3000.00,'WiFi, Fan, Study Table','available'),
('A-104','A',1,'single','male',1,3000.00,'WiFi, Fan, Study Table','available'),
('A-105','A',1,'single','male',1,3000.00,'WiFi, AC, Wardrobe','available'),
-- Floor 1: Double rooms (A-106 to A-110)
('A-106','A',1,'double','male',2,2000.00,'WiFi, Fan, Study Tables','available'),
('A-107','A',1,'double','male',2,2000.00,'WiFi, Fan, Study Tables','available'),
('A-108','A',1,'double','male',2,2000.00,'WiFi, AC, Study Tables, Wardrobe','available'),
('A-109','A',1,'double','male',2,2000.00,'WiFi, Fan, Study Tables','available'),
('A-110','A',1,'double','male',2,2000.00,'WiFi, Fan, Study Tables','available'),
-- Floor 1: Triple rooms (A-111 to A-113)
('A-111','A',1,'triple','male',3,1500.00,'WiFi, Fan, Study Tables','available'),
('A-112','A',1,'triple','male',3,1500.00,'WiFi, Fan, Study Tables','available'),
('A-113','A',1,'triple','male',3,1500.00,'WiFi, Fan','available'),
-- Floor 2: Mix
('A-201','A',2,'single','male',1,3000.00,'WiFi, AC, Balcony','available'),
('A-202','A',2,'single','male',1,3000.00,'WiFi, AC, Balcony','available'),
('A-203','A',2,'double','male',2,2000.00,'WiFi, AC, Study Tables','available'),
('A-204','A',2,'double','male',2,2000.00,'WiFi, Fan, Study Tables','available'),
('A-205','A',2,'double','male',2,2000.00,'WiFi, Fan','available'),
('A-206','A',2,'triple','male',3,1500.00,'WiFi, Fan, Study Tables','available'),
('A-207','A',2,'triple','male',3,1500.00,'WiFi, Fan','available'),
-- Floor 3
('A-301','A',3,'single','male',1,3000.00,'WiFi, AC, Study Table','available'),
('A-302','A',3,'double','male',2,2000.00,'WiFi, Fan, Study Tables','available'),
('A-303','A',3,'double','male',2,2000.00,'WiFi, AC, Study Tables','available'),
('A-304','A',3,'triple','male',3,1500.00,'WiFi, Fan','available'),
('A-305','A',3,'triple','male',3,1500.00,'WiFi, Fan, Study Tables','available'),
-- Floor 4
('A-401','A',4,'single','male',1,3000.00,'WiFi, AC, City View','available'),
('A-402','A',4,'double','male',2,2000.00,'WiFi, Fan, Study Tables','available'),
('A-403','A',4,'triple','male',3,1500.00,'WiFi, Fan','available');

-- Block B — Female (Floors 1-4)
INSERT INTO rooms (room_number, block, floor, room_type, gender_type, max_occupancy, monthly_rent, amenities, status) VALUES
('B-101','B',1,'single','female',1,3000.00,'WiFi, AC, Study Table, Dressing Mirror','available'),
('B-102','B',1,'single','female',1,3000.00,'WiFi, AC, Study Table','available'),
('B-103','B',1,'double','female',2,2000.00,'WiFi, Fan, Study Tables','available'),
('B-104','B',1,'double','female',2,2000.00,'WiFi, AC, Study Tables','available'),
('B-105','B',1,'triple','female',3,1500.00,'WiFi, Fan, Study Tables','available'),
('B-106','B',1,'triple','female',3,1500.00,'WiFi, Fan','available'),
('B-201','B',2,'single','female',1,3000.00,'WiFi, AC, Balcony','available'),
('B-202','B',2,'double','female',2,2000.00,'WiFi, Fan, Study Tables','available'),
('B-203','B',2,'double','female',2,2000.00,'WiFi, AC, Balcony','available'),
('B-204','B',2,'triple','female',3,1500.00,'WiFi, Fan','available'),
('B-301','B',3,'single','female',1,3000.00,'WiFi, AC, Study Table','available'),
('B-302','B',3,'double','female',2,2000.00,'WiFi, Fan, Study Tables','available'),
('B-303','B',3,'triple','female',3,1500.00,'WiFi, Fan, Study Tables','available'),
('B-401','B',4,'single','female',1,3000.00,'WiFi, AC, City View','available'),
('B-402','B',4,'double','female',2,2000.00,'WiFi, Fan, Study Tables','available'),
('B-403','B',4,'triple','female',3,1500.00,'WiFi, Fan','available');
