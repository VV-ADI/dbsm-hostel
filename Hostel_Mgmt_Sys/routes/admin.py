from flask import Blueprint, render_template, request, redirect, url_for, flash, session
from routes.decorators import admin_required
from models.user import get_all_students, get_user_by_id
from models.room import get_all_rooms, get_available_rooms
from models.allocation import admin_reassign_room, get_active_allocation, deallocate_room
from models.notice import get_all_notices

admin_bp = Blueprint('admin', __name__, url_prefix='/admin')


@admin_bp.route('/students')
@admin_required
def students():
    q = request.args.get('q', '').strip()
    student_list = get_all_students(filter_by=q or None)
    return render_template('admin/students.html', students=student_list, q=q)


@admin_bp.route('/students/<int:user_id>/reassign', methods=['GET', 'POST'])
@admin_required
def reassign_room(user_id):
    student = get_user_by_id(user_id)
    if not student:
        flash('Student not found.', 'warning')
        return redirect(url_for('admin.students'))

    if request.method == 'POST':
        new_room_id = request.form.get('room_id')
        remarks = request.form.get('remarks', '')
        admin_reassign_room(user_id, int(new_room_id), session['user_id'], remarks)
        flash(f'Room reassigned for {student["full_name"]}.', 'success')
        return redirect(url_for('admin.students'))

    available = get_available_rooms(student['gender'], student['room_pref_type'])
    current_alloc = get_active_allocation(user_id)
    return render_template('admin/rooms_admin.html',
                           student=student, available=available, current_alloc=current_alloc)


@admin_bp.route('/rooms')
@admin_required
def rooms_admin():
    room_list = get_all_rooms()
    return render_template('admin/rooms_admin.html', rooms=room_list, student=None)


@admin_bp.route('/notices')
@admin_required
def notices_admin():
    notice_list = get_all_notices()
    return render_template('admin/notices_admin.html', notices=notice_list)
