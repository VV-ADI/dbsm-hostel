from flask import Blueprint, render_template, request, redirect, url_for, flash, session, jsonify
from routes.decorators import login_required, admin_required
from models.notice import post_notice, get_active_notices, get_all_notices, delete_notice

notices_bp = Blueprint('notices', __name__)


@notices_bp.route('/notices')
@login_required
def notices():
    notice_list = get_active_notices()
    return render_template('notices.html', notices=notice_list)


@notices_bp.route('/admin/notices/post', methods=['POST'])
@admin_required
def post():
    expiry = request.form.get('expiry_date') or None
    post_notice(
        title=request.form.get('title'),
        content=request.form.get('content'),
        priority=request.form.get('priority', 'normal'),
        expiry_date=expiry,
        admin_id=session['user_id'],
    )
    flash('Notice posted successfully.', 'success')
    return redirect(url_for('admin.notices_admin'))


@notices_bp.route('/admin/notices/<int:notice_id>/delete', methods=['POST'])
@admin_required
def delete(notice_id):
    delete_notice(notice_id)
    return jsonify({'success': True, 'message': 'Notice deleted.'})
