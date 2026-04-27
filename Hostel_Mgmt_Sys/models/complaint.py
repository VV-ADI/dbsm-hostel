from models.db import execute_query


def raise_complaint(user_id, room_id, category, description, priority):
    return execute_query(
        """INSERT INTO complaints (user_id, room_id, category, description, priority)
           VALUES (%s,%s,%s,%s,%s)""",
        (user_id, room_id, category, description, priority),
        fetch=None, commit=True
    )


def get_student_complaints(user_id):
    return execute_query(
        "SELECT * FROM complaints WHERE user_id=%s ORDER BY raised_at DESC",
        (user_id,)
    )


def get_all_complaints(status=None, priority=None, category=None):
    sql = """
        SELECT c.*, u.full_name, u.email, r.room_number
        FROM complaints c
        JOIN users u ON u.user_id = c.user_id
        LEFT JOIN rooms r ON r.room_id = c.room_id
        WHERE 1=1
    """
    params = []
    if status:
        sql += " AND c.status=%s"; params.append(status)
    if priority:
        sql += " AND c.priority=%s"; params.append(priority)
    if category:
        sql += " AND c.category=%s"; params.append(category)
    sql += " ORDER BY c.raised_at DESC"
    return execute_query(sql, tuple(params))


def update_status(complaint_id, status, admin_remarks=None):
    resolved_at = "NOW()" if status in ('resolved', 'closed') else "NULL"
    sql = f"""
        UPDATE complaints
        SET status=%s, admin_remarks=COALESCE(%s, admin_remarks),
            resolved_at=IF(%s IN ('resolved','closed'), NOW(), resolved_at)
        WHERE complaint_id=%s
    """
    execute_query(sql, (status, admin_remarks, status, complaint_id), fetch=None, commit=True)
    return True


def get_complaint_by_id(complaint_id):
    sql = """
        SELECT c.*, u.full_name, u.email, r.room_number
        FROM complaints c
        JOIN users u ON u.user_id = c.user_id
        LEFT JOIN rooms r ON r.room_id = c.room_id
        WHERE c.complaint_id=%s
    """
    return execute_query(sql, (complaint_id,), fetch='one')
