from datetime import date
from models.db import execute_query, call_procedure
from config import Config


def create_fee_records(user_id, room_id):
    """Insert room_rent, mess_fee, maintenance_fee, security_deposit for the current semester."""
    room = execute_query("SELECT room_type, monthly_rent FROM rooms WHERE room_id=%s",
                         (room_id,), fetch='one')
    rent = room['monthly_rent'] if room else Config.DEFAULT_ROOM_RENT_DOUBLE

    today = date.today()
    # due date: last day of current month
    import calendar
    last_day = calendar.monthrange(today.year, today.month)[1]
    due = date(today.year, today.month, last_day)
    semester = (today.month // 6) + 1  # rough semester: 1 or 2

    records = [
        ('room_rent', rent, due),
        ('mess_fee', Config.DEFAULT_MESS_FEE, due),
        ('maintenance_fee', Config.DEFAULT_MAINTENANCE_FEE, due),
        ('security_deposit', Config.SECURITY_DEPOSIT, due),
    ]
    for fee_type, amount, d in records:
        execute_query(
            """INSERT INTO fees (user_id, fee_type, amount, due_date, semester)
               VALUES (%s,%s,%s,%s,%s)""",
            (user_id, fee_type, amount, d, semester),
            fetch=None, commit=True
        )


def get_student_fees(user_id):
    return execute_query(
        "SELECT * FROM fees WHERE user_id=%s ORDER BY due_date DESC",
        (user_id,)
    )


def mark_as_paid(fee_id, paid_date):
    """Calls sp_process_fee_payment. Returns (status, late_fee, message)."""
    result = call_procedure('sp_process_fee_payment', (fee_id, paid_date, 0, 0.0, ''))
    return int(result[2]), result[3], result[4]


def get_all_dues(status_filter=None):
    sql = "SELECT * FROM fee_summary_view"
    params = []
    if status_filter:
        sql = """
            SELECT fsv.* FROM fee_summary_view fsv
            WHERE fsv.user_id IN (
                SELECT DISTINCT user_id FROM fees WHERE status=%s
            )
        """
        params = [status_filter]
    sql += " ORDER BY balance_due DESC"
    return execute_query(sql, tuple(params))


def get_fee_summary(user_id):
    return execute_query(
        "SELECT * FROM fee_summary_view WHERE user_id=%s",
        (user_id,), fetch='one'
    )


def get_all_fees_admin(status=None):
    sql = """
        SELECT f.*, u.full_name, u.email
        FROM fees f
        JOIN users u ON u.user_id = f.user_id
        WHERE 1=1
    """
    params = []
    if status:
        sql += " AND f.status=%s"; params.append(status)
    sql += " ORDER BY f.due_date, u.full_name"
    return execute_query(sql, tuple(params))
