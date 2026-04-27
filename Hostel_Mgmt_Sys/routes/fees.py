from flask import Blueprint, render_template, request, redirect, url_for, flash, session, jsonify
from routes.decorators import login_required, admin_required
from models.fee import get_student_fees, get_fee_summary, mark_as_paid, get_all_fees_admin, get_all_dues
from datetime import date

fees_bp = Blueprint('fees', __name__)


@fees_bp.route('/fees')
@login_required
def fees():
    user_id = session['user_id']
    fee_list = get_student_fees(user_id)
    summary = get_fee_summary(user_id)
    today = date.today()
    return render_template('fees.html', fees=fee_list, summary=summary, today=today)


@fees_bp.route('/fees/pay/<int:fee_id>', methods=['POST'])
@admin_required
def pay_fee(fee_id):
    paid_date = request.form.get('paid_date') or str(date.today())
    status_code, late_fee, message = mark_as_paid(fee_id, paid_date)
    codes = {0: 'success', 1: 'Fee not found.', 2: 'Fee already paid.', 3: 'Invalid date.'}
    if status_code == 0:
        return jsonify({'success': True, 'message': 'Payment recorded.', 'late_fee': float(late_fee or 0)})
    return jsonify({'success': False, 'message': codes.get(status_code, message)})


@fees_bp.route('/admin/fees')
@admin_required
def admin_fees():
    status_filter = request.args.get('status', '')
    fee_list = get_all_fees_admin(status=status_filter or None)
    dues = get_all_dues()
    today = date.today()
    return render_template('admin/fees_admin.html', fees=fee_list, dues=dues,
                           status_filter=status_filter, today=today)
