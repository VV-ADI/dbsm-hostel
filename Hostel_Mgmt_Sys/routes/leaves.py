from flask import Blueprint, render_template, request, redirect, url_for, flash, session, jsonify
from routes.decorators import login_required, admin_required
from models.leave import apply_leave, get_student_leaves, get_all_leaves, approve_leave, reject_leave

leaves_bp = Blueprint('leaves', __name__)


@leaves_bp.route('/leaves')
@login_required
def leaves():
    user_id = session['user_id']
    leave_list = get_student_leaves(user_id)
    return render_template('leaves.html', leaves=leave_list)


@leaves_bp.route('/leaves/apply', methods=['POST'])
@login_required
def apply():
    user_id = session['user_id']
    lid, message = apply_leave(
        user_id=user_id,
        leave_type=request.form.get('leave_type'),
        from_date=request.form.get('from_date'),
        to_date=request.form.get('to_date'),
        reason=request.form.get('reason'),
        destination=request.form.get('destination'),
        emergency_contact=request.form.get('emergency_contact'),
    )
    flash(message, 'success' if lid else 'danger')
    return redirect(url_for('leaves.leaves'))


@leaves_bp.route('/leaves/<int:leave_id>/approve', methods=['POST'])
@admin_required
def approve(leave_id):
    remarks = request.form.get('admin_remarks', '')
    approve_leave(leave_id, session['user_id'], remarks)
    return jsonify({'success': True, 'message': 'Leave approved.'})


@leaves_bp.route('/leaves/<int:leave_id>/reject', methods=['POST'])
@admin_required
def reject(leave_id):
    remarks = request.form.get('admin_remarks', 'No remarks.')
    reject_leave(leave_id, session['user_id'], remarks)
    return jsonify({'success': True, 'message': 'Leave rejected.'})


@leaves_bp.route('/admin/leaves')
@admin_required
def admin_leaves():
    status = request.args.get('status', 'pending')
    leave_list = get_all_leaves(status=status or None)
    return render_template('admin/leaves_admin.html', leaves=leave_list, status=status)
