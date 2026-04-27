from werkzeug.security import generate_password_hash, check_password_hash
from models.db import execute_query


def create_user(full_name, email, password, phone, gender, department,
                year, room_pref, id_proof_type, id_proof_number, emergency_contact):
    password_hash = generate_password_hash(password)
    sql = """
        INSERT INTO users
            (full_name, email, password_hash, phone, gender, department,
             year_of_study, room_pref_type, id_proof_type, id_proof_number, emergency_contact)
        VALUES (%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s)
    """
    return execute_query(
        sql,
        (full_name, email, password_hash, phone, gender, department,
         year, room_pref, id_proof_type, id_proof_number, emergency_contact),
        fetch=None, commit=True
    )


def get_user_by_email(email):
    return execute_query("SELECT * FROM users WHERE email=%s", (email,), fetch='one')


def get_user_by_id(user_id):
    return execute_query("SELECT * FROM users WHERE user_id=%s", (user_id,), fetch='one')


def verify_password(password_hash, plain):
    return check_password_hash(password_hash, plain)


def get_all_students(filter_by=None):
    sql = "SELECT * FROM users WHERE role='student'"
    params = []
    if filter_by:
        sql += " AND (full_name LIKE %s OR email LIKE %s OR department LIKE %s)"
        like = f"%{filter_by}%"
        params = [like, like, like]
    sql += " ORDER BY full_name"
    return execute_query(sql, tuple(params))


def update_user(user_id, **kwargs):
    if not kwargs:
        return False
    sets = ', '.join(f"{k}=%s" for k in kwargs)
    values = list(kwargs.values()) + [user_id]
    execute_query(f"UPDATE users SET {sets} WHERE user_id=%s", tuple(values), fetch=None, commit=True)
    return True
