from flask import Blueprint, render_template, request, redirect, url_for, flash, session
from routes.decorators import login_required, admin_required
from models.room import get_all_rooms, get_room_by_id, search_rooms, update_room_status, get_room_occupants
from models.allocation import get_student_room, deallocate_room, get_active_allocation, admin_reassign_room

rooms_bp = Blueprint('rooms', __name__)


@rooms_bp.route('/rooms')
@login_required
def rooms():
    block = request.args.get('block', '')
    room_type = request.args.get('room_type', '')
    status = request.args.get('status', '')
    gender_type = request.args.get('gender_type', '')
    q = request.args.get('q', '').strip()

    if q:
        room_list = search_rooms(q)
    else:
        room_list = get_all_rooms(
            block=block or None,
            room_type=room_type or None,
            status=status or None,
            gender_type=gender_type or None
        )
    return render_template('rooms.html', rooms=room_list,
                           block=block, room_type=room_type, status=status,
                           gender_type=gender_type, q=q)


@rooms_bp.route('/my-room')
@login_required
def my_room():
    user_id = session['user_id']
    room_info = get_student_room(user_id)
    occupants = []
    if room_info:
        room = get_room_by_id(
            execute_room_id_from_view(room_info)
        )
        occupants = get_room_occupants(execute_room_id_from_view(room_info))
    return render_template('my_room.html', room_info=room_info, occupants=occupants)


def execute_room_id_from_view(room_info):
    from models.db import execute_query
    r = execute_query("SELECT room_id FROM rooms WHERE room_number=%s",
                      (room_info['room_number'],), fetch='one')
    return r['room_id'] if r else None


@rooms_bp.route('/rooms/vacate', methods=['POST'])
@login_required
def vacate():
    user_id = session['user_id']
    alloc = get_active_allocation(user_id)
    if alloc:
        deallocate_room(alloc['allocation_id'])
        flash('Vacate request submitted. Room released.', 'success')
    else:
        flash('No active room allocation found.', 'warning')
    return redirect(url_for('rooms.my_room'))
