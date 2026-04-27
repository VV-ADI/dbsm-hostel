from models.db import execute_query, call_procedure


def allocate_room(user_id, gender, room_pref, allocated_by=None):
    """Calls sp_allocate_room and returns (status_code, room_id, message)."""
    result = call_procedure('sp_allocate_room',
                            (user_id, gender, room_pref, allocated_by, 0, 0, ''))
    return int(result[4]), result[5], result[6]


def get_student_room(user_id):
    return execute_query(
        "SELECT * FROM student_room_view WHERE user_id=%s",
        (user_id,), fetch='one'
    )


def deallocate_room(allocation_id):
    execute_query(
        "UPDATE room_allocations SET status='vacated', vacated_at=NOW() WHERE allocation_id=%s",
        (allocation_id,), fetch=None, commit=True
    )
    return True


def get_allocation_history(user_id):
    sql = """
        SELECT ra.*, r.room_number, r.block, r.floor, r.room_type
        FROM room_allocations ra
        JOIN rooms r ON r.room_id = ra.room_id
        WHERE ra.user_id=%s
        ORDER BY ra.allocated_at DESC
    """
    return execute_query(sql, (user_id,))


def get_active_allocation(user_id):
    return execute_query(
        "SELECT * FROM room_allocations WHERE user_id=%s AND status='active'",
        (user_id,), fetch='one'
    )


def admin_reassign_room(user_id, new_room_id, admin_id, remarks=''):
    """Vacate current allocation then create a new one."""
    active = get_active_allocation(user_id)
    if active:
        deallocate_room(active['allocation_id'])
    execute_query(
        """INSERT INTO room_allocations (user_id, room_id, allocated_by, remarks)
           VALUES (%s,%s,%s,%s)""",
        (user_id, new_room_id, admin_id, remarks),
        fetch=None, commit=True
    )
    return True
