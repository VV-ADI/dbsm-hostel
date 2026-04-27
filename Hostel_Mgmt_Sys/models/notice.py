from datetime import date
from models.db import execute_query


def post_notice(title, content, priority, expiry_date, admin_id):
    return execute_query(
        "INSERT INTO notices (title, content, priority, expiry_date, posted_by) VALUES (%s,%s,%s,%s,%s)",
        (title, content, priority, expiry_date, admin_id),
        fetch=None, commit=True
    )


def get_active_notices():
    return execute_query(
        """SELECT n.*, u.full_name AS posted_by_name
           FROM notices n
           LEFT JOIN users u ON u.user_id = n.posted_by
           WHERE n.expiry_date >= %s OR n.expiry_date IS NULL
           ORDER BY FIELD(n.priority,'urgent','important','normal'), n.created_at DESC""",
        (date.today(),)
    )


def get_all_notices():
    return execute_query(
        """SELECT n.*, u.full_name AS posted_by_name
           FROM notices n
           LEFT JOIN users u ON u.user_id = n.posted_by
           ORDER BY n.created_at DESC"""
    )


def delete_notice(notice_id):
    execute_query("DELETE FROM notices WHERE notice_id=%s", (notice_id,), fetch=None, commit=True)
    return True
