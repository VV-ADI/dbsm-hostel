from flask import Blueprint, render_template, request, redirect, url_for, flash, session, jsonify
from routes.decorators import login_required, admin_required
from models.visitor import (register_visitor, get_student_visitors, get_all_visitors,
                             approve_visitor, reject_visitor, checkin_visitor, checkout_visitor)

visitors_bp = Blueprint('visitors', __name__)


@visitors_bp.route('/visitors')
@login_required
def visitors():
    user_id = session['user_id']
    visitor_list = get_student_visitors(user_id)
    return render_template('visitors.html', visitors=visitor_list)


@visitors_bp.route('/visitors/register', methods=['POST'])
@login_required
def register():
    user_id = session['user_id']
    expected_arrival = request.form.get('expected_arrival')
    vid, message = register_visitor(
        user_id=user_id,
        name=request.form.get('visitor_name'),
        relation=request.form.get('relation'),
        id_type=request.form.get('id_proof_type'),
        id_number=request.form.get('id_proof_number'),
        purpose=request.form.get('purpose'),
        expected_arrival=expected_arrival,
    )
    if vid:
        flash(message, 'success')
    else:
        flash(message, 'danger')
    return redirect(url_for('visitors.visitors'))


@visitors_bp.route('/visitors/<int:visitor_id>/approve', methods=['POST'])
@admin_required
def approve(visitor_id):
    remarks = request.form.get('admin_remarks', '')
    approve_visitor(visitor_id, remarks)
    return jsonify({'success': True, 'message': 'Visitor approved.'})


@visitors_bp.route('/visitors/<int:visitor_id>/reject', methods=['POST'])
@admin_required
def reject(visitor_id):
    remarks = request.form.get('admin_remarks', '')
    reject_visitor(visitor_id, remarks)
    return jsonify({'success': True, 'message': 'Visitor rejected.'})


@visitors_bp.route('/visitors/<int:visitor_id>/checkin', methods=['POST'])
@admin_required
def checkin(visitor_id):
    checkin_visitor(visitor_id)
    return jsonify({'success': True, 'message': 'Visitor checked in.'})


@visitors_bp.route('/visitors/<int:visitor_id>/checkout', methods=['POST'])
@admin_required
def checkout(visitor_id):
    checkout_visitor(visitor_id)
    return jsonify({'success': True, 'message': 'Visitor checked out.'})


@visitors_bp.route('/admin/visitors')
@admin_required
def admin_visitors():
    status = request.args.get('status', '')
    visitor_list = get_all_visitors(status=status or None)
    return render_template('admin/visitors_admin.html', visitors=visitor_list, status=status)
