from models.db import execute_query


def get_all_rooms(block=None, room_type=None, status=None, gender_type=None):
    sql = "SELECT * FROM room_occupancy_view WHERE 1=1"
    params = []
    if block:
        sql += " AND block=%s"; params.append(block)
    if room_type:
        sql += " AND room_type=%s"; params.append(room_type)
    if status:
        sql += " AND status=%s"; params.append(status)
    if gender_type:
        sql += " AND gender_type=%s"; params.append(gender_type)
    sql += " ORDER BY block, floor, room_number"
    return execute_query(sql, tuple(params))


def get_available_rooms(gender, room_type):
    sql = """
        SELECT * FROM room_occupancy_view
        WHERE (gender_type=%s OR gender_type='mixed')
          AND room_type=%s
          AND status='available'
          AND beds_available > 0
        ORDER BY block, floor
    """
    return execute_query(sql, (gender, room_type))


def get_room_by_id(room_id):
    return execute_query("SELECT * FROM rooms WHERE room_id=%s", (room_id,), fetch='one')


def update_room_status(room_id, status):
    execute_query(
        "UPDATE rooms SET status=%s WHERE room_id=%s",
        (status, room_id), fetch=None, commit=True
    )
    return True


def search_rooms(query):
    like = f"%{query}%"
    sql = """
        SELECT * FROM room_occupancy_view
        WHERE room_number LIKE %s OR block LIKE %s
        ORDER BY block, floor
    """
    return execute_query(sql, (like, like))


def get_room_occupants(room_id):
    sql = """
        SELECT u.user_id, u.full_name, u.email, u.phone, u.department, u.year_of_study,
               ra.allocated_at
        FROM room_allocations ra
        JOIN users u ON u.user_id = ra.user_id
        WHERE ra.room_id=%s AND ra.status='active'
    """
    return execute_query(sql, (room_id,))
