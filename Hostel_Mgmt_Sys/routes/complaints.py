from flask import Blueprint, render_template, request, redirect, url_for, flash, session, jsonify
from routes.decorators import login_required, admin_required
from models.complaint import raise_complaint, get_student_complaints, get_all_complaints, update_status, get_complaint_by_id
from models.allocation import get_active_allocation
from models.db import execute_query

complaints_bp = Blueprint('complaints', __name__)


@complaints_bp.route('/complaints')
@login_required
def complaints():
    user_id = session['user_id']
    complaint_list = get_student_complaints(user_id)
    return render_template('complaints.html', complaints=complaint_list)


@complaints_bp.route('/complaints/raise', methods=['POST'])
@login_required
def raise_new():
    user_id = session['user_id']
    alloc = get_active_allocation(user_id)
    room_id = None
    if alloc:
        room_id = alloc['room_id']

    cid = raise_complaint(
        user_id=user_id,
        room_id=room_id,
        category=request.form.get('category'),
        description=request.form.get('description'),
        priority=request.form.get('priority', 'medium'),
    )
    flash('Complaint raised successfully.', 'success')
    return redirect(url_for('complaints.complaints'))


@complaints_bp.route('/complaints/<int:complaint_id>')
@login_required
def complaint_detail(complaint_id):
    c = get_complaint_by_id(complaint_id)
    if not c:
        flash('Complaint not found.', 'warning')
        return redirect(url_for('complaints.complaints'))
    # Students can only see their own
    if session.get('role') != 'admin' and c['user_id'] != session['user_id']:
        flash('Access denied.', 'danger')
        return redirect(url_for('complaints.complaints'))
    return render_template('complaint_detail.html', complaint=c)


@complaints_bp.route('/complaints/<int:complaint_id>/status', methods=['POST'])
@admin_required
def update_complaint_status(complaint_id):
    new_status = request.form.get('status')
    remarks = request.form.get('admin_remarks', '')
    update_status(complaint_id, new_status, remarks)
    return jsonify({'success': True, 'message': f'Status updated to {new_status}.', 'status': new_status})


@complaints_bp.route('/admin/complaints')
@admin_required
def admin_complaints():
    status = request.args.get('status', '')
    priority = request.args.get('priority', '')
    category = request.args.get('category', '')
    complaint_list = get_all_complaints(
        status=status or None,
        priority=priority or None,
        category=category or None
    )
    return render_template('admin/complaints_admin.html',
                           complaints=complaint_list,
                           status=status, priority=priority, category=category)
