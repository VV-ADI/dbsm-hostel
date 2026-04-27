from datetime import date
from models.db import execute_query


def apply_leave(user_id, leave_type, from_date, to_date, reason, destination, emergency_contact):
    # Only one active leave allowed
    active = execute_query(
        "SELECT leave_id FROM leaves WHERE user_id=%s AND status='pending'",
        (user_id,), fetch='one'
    )
    if active:
        return None, "You already have a pending leave application."

    lid = execute_query(
        """INSERT INTO leaves
               (user_id, leave_type, from_date, to_date, reason, destination, emergency_contact)
           VALUES (%s,%s,%s,%s,%s,%s,%s)""",
        (user_id, leave_type, from_date, to_date, reason, destination, emergency_contact),
        fetch=None, commit=True
    )
    return lid, "Leave application submitted."


def get_student_leaves(user_id):
    return execute_query(
        "SELECT * FROM leaves WHERE user_id=%s ORDER BY applied_at DESC",
        (user_id,)
    )


def get_all_leaves(status=None):
    sql = """
        SELECT l.*, u.full_name, u.email
        FROM leaves l
        JOIN users u ON u.user_id = l.user_id
        WHERE 1=1
    """
    params = []
    if status:
        sql += " AND l.status=%s"; params.append(status)
    sql += " ORDER BY l.applied_at DESC"
    return execute_query(sql, tuple(params))


def approve_leave(leave_id, admin_id, remarks=None):
    execute_query(
        """UPDATE leaves
           SET status='approved', admin_remarks=%s, reviewed_at=NOW(), reviewed_by=%s
           WHERE leave_id=%s""",
        (remarks, admin_id, leave_id), fetch=None, commit=True
    )
    return True


def reject_leave(leave_id, admin_id, remarks):
    execute_query(
        """UPDATE leaves
           SET status='rejected', admin_remarks=%s, reviewed_at=NOW(), reviewed_by=%s
           WHERE leave_id=%s""",
        (remarks, admin_id, leave_id), fetch=None, commit=True
    )
    return True
