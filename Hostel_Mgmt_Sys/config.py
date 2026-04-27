class Config:
    SECRET_KEY = 'hostel-mgmt-secret-key-2026'
    MYSQL_HOST = 'localhost'
    MYSQL_PORT = 3306
    MYSQL_USER = 'root'
    MYSQL_PASSWORD = 'aditya'
    MYSQL_DATABASE = 'hostel_management'

    # Hostel rules
    LATE_FEE_RATE_PER_WEEK   = 0.02    # 2% per week
    MAX_VISITORS_PER_DAY     = 2
    LEAVE_MIN_NOTICE_DAYS    = 1
    DEFAULT_ROOM_RENT_SINGLE = 3000
    DEFAULT_ROOM_RENT_DOUBLE = 2000
    DEFAULT_ROOM_RENT_TRIPLE = 1500
    DEFAULT_MESS_FEE         = 2500
    DEFAULT_MAINTENANCE_FEE  = 500
    SECURITY_DEPOSIT         = 5000
