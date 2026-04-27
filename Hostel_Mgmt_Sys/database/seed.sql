-- ============================================================
-- seed.sql  — Sample mess menu + notices
-- ============================================================

-- ---- Mess Menu (current week, Monday start) ----------------
SET @ws = DATE_SUB(CURDATE(), INTERVAL WEEKDAY(CURDATE()) DAY);

INSERT INTO mess_menu (day_of_week, meal_type, menu_items, week_start)
VALUES
('Monday','breakfast','Idli, Sambar, Coconut Chutney, Tea/Coffee',@ws),
('Monday','lunch','Rice, Dal Tadka, Jeera Aloo, Chapati, Salad',@ws),
('Monday','snacks','Bread Pakora, Masala Chai',@ws),
('Monday','dinner','Roti, Paneer Butter Masala, Rice, Raita',@ws),

('Tuesday','breakfast','Poha, Jalebi, Banana, Tea/Coffee',@ws),
('Tuesday','lunch','Rajma Chawal, Cucumber Raita, Salad',@ws),
('Tuesday','snacks','Samosa, Green Chutney, Tea',@ws),
('Tuesday','dinner','Chapati, Chole, Rice, Pickle',@ws),

('Wednesday','breakfast','Aloo Paratha, Curd, Pickle, Tea/Coffee',@ws),
('Wednesday','lunch','Rice, Sambar, Kadala Curry, Papad',@ws),
('Wednesday','snacks','Maggi Noodles, Tea',@ws),
('Wednesday','dinner','Roti, Mix Veg, Dal, Rice',@ws),

('Thursday','breakfast','Upma, Coconut Chutney, Boiled Egg, Tea/Coffee',@ws),
('Thursday','lunch','Curd Rice, Pickle, Lemon Rice, Papad',@ws),
('Thursday','snacks','Veg Puff, Tea',@ws),
('Thursday','dinner','Roti, Egg Curry / Paneer Curry, Rice, Raita',@ws),

('Friday','breakfast','Dosa, Sambar, Tomato Chutney, Tea/Coffee',@ws),
('Friday','lunch','Biryani, Raita, Salan, Salad',@ws),
('Friday','snacks','Pakora, Sweet Chai',@ws),
('Friday','dinner','Roti, Dal Makhani, Jeera Rice',@ws),

('Saturday','breakfast','Puri Bhaji, Curd, Tea/Coffee',@ws),
('Saturday','lunch','Special Meal — Biryani, Chicken / Soya Curry, Raita',@ws),
('Saturday','snacks','Cake Slice, Cold Drink',@ws),
('Saturday','dinner','Roti, Dal, Aloo Sabzi, Rice, Ice Cream',@ws),

('Sunday','breakfast','Bread Toast, Butter, Jam, Boiled Egg, Tea/Coffee',@ws),
('Sunday','lunch','Pav Bhaji, Raita, Salad',@ws),
('Sunday','snacks','Fruit Salad, Juice',@ws),
('Sunday','dinner','Special Dinner — Paneer Biryani / Chicken Biryani, Raita, Kheer',@ws)

ON DUPLICATE KEY UPDATE menu_items = VALUES(menu_items);

-- ---- Notices ------------------------------------------------
INSERT INTO notices (title, content, priority, expiry_date)
VALUES
('🚨 Water Supply Shutdown Tomorrow',
 'Water supply will be shut off on 28 April from 10 AM to 2 PM for pipeline maintenance. Kindly store water in advance.',
 'urgent',
 DATE_ADD(CURDATE(), INTERVAL 7 DAY)),

('📌 Hostel Fee Due — Semester 1',
 'All students are reminded that Semester 1 hostel fees are due by 30 April 2026. Late fees will apply post due date. Contact warden\'s office for any issues.',
 'important',
 DATE_ADD(CURDATE(), INTERVAL 14 DAY)),

('📣 Sports Day Celebration',
 'Annual Sports Day will be held on 5 May 2026 at the college ground. All hostel students are encouraged to participate.',
 'normal',
 DATE_ADD(CURDATE(), INTERVAL 20 DAY)),

('🔒 Hostel Gate Timings Updated',
 'Effective immediately, hostel gates will close at 10:00 PM on weekdays and 11:00 PM on weekends. Entry post closing time requires prior permission.',
 'important',
 DATE_ADD(CURDATE(), INTERVAL 30 DAY)),

('🎉 Cultural Night — This Friday',
 'Hostel Cultural Night is scheduled for this Friday, 2 May at 7 PM in the Common Room. Come join us for performances and fun!',
 'normal',
 DATE_ADD(CURDATE(), INTERVAL 5 DAY)),

('📋 Room Inspection Notice',
 'Quarterly room inspection will be conducted on 3 May. Please ensure your rooms are tidy and all hostel property is in good condition.',
 'normal',
 DATE_ADD(CURDATE(), INTERVAL 10 DAY));
