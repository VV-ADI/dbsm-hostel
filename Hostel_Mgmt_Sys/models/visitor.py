from datetime import datetime, date
from models.db import execute_query
from config import Config


def generate_gate_pass():
    year = datetime.now().year
    last = execute_query(
        "SELECT gate_pass_number FROM visitors WHERE gate_pass_number IS NOT NULL ORDER BY visitor_id DESC LIMIT 1",
        fetch='one'
    )
    if last and last['gate_pass_number']:
        try:
            num = int(last['gate_pass_number'].split('-')[-1]) + 1
        except Exception:
            num = 1
    else:
        num = 1
    return f"GP-{year}-{num:05d}"


def register_visitor(user_id, name, relation, id_type, id_number, purpose, expected_arrival):
    # Max 2 active registrations per student per day
    today = date.today()
    count = execute_query(
        """SELECT COUNT(*) AS cnt FROM visitors
           WHERE user_id=%s AND DATE(expected_arrival)=%s
             AND status NOT IN ('rejected','checked_out')""",
        (user_id, today), fetch='one'
    )
    if count and count['cnt'] >= Config.MAX_VISITORS_PER_DAY:
        return None, "Max 2 visitor registrations allowed per day."

    gate_pass = generate_gate_pass()
    vid = execute_query(
        """INSERT INTO visitors
               (user_id, visitor_name, relation, id_proof_type, id_proof_number,
                purpose, expected_arrival, gate_pass_number)
           VALUES (%s,%s,%s,%s,%s,%s,%s,%s)""",
        (user_id, name, relation, id_type, id_number, purpose, expected_arrival, gate_pass),
        fetch=None, commit=True
    )
    return vid, "Visitor registered successfully."


def get_student_visitors(user_id):
    return execute_query(
        "SELECT * FROM visitors WHERE user_id=%s ORDER BY registered_at DESC",
        (user_id,)
    )


def get_all_visitors(status=None):
    sql = """
        SELECT v.*, u.full_name AS student_name, u.email AS student_email
        FROM visitors v
        JOIN users u ON u.user_id = v.user_id
        WHERE 1=1
    """
    params = []
    if status:
        sql += " AND v.status=%s"; params.append(status)
    sql += " ORDER BY v.expected_arrival DESC"
    return execute_query(sql, tuple(params))


def approve_visitor(visitor_id, admin_remarks=None):
    execute_query(
        "UPDATE visitors SET status='approved', admin_remarks=%s WHERE visitor_id=%s",
        (admin_remarks, visitor_id), fetch=None, commit=True
    )
    return True


def reject_visitor(visitor_id, admin_remarks=None):
    execute_query(
        "UPDATE visitors SET status='rejected', admin_remarks=%s WHERE visitor_id=%s",
        (admin_remarks, visitor_id), fetch=None, commit=True
    )
    return True


def checkin_visitor(visitor_id):
    execute_query(
        "UPDATE visitors SET status='checked_in', check_in_time=NOW() WHERE visitor_id=%s",
        (visitor_id,), fetch=None, commit=True
    )
    return True


def checkout_visitor(visitor_id):
    execute_query(
        "UPDATE visitors SET status='checked_out', check_out_time=NOW() WHERE visitor_id=%s",
        (visitor_id,), fetch=None, commit=True
    )
    return True
