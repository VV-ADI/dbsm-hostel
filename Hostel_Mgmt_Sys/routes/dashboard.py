from flask import Blueprint, render_template, redirect, url_for, session
from routes.decorators import login_required
from models.allocation import get_student_room
from models.fee import get_fee_summary
from models.complaint import get_student_complaints, get_all_complaints
from models.leave import get_student_leaves, get_all_leaves
from models.notice import get_active_notices
from models.mess import get_avg_rating
from models.visitor import get_all_visitors
from models.db import execute_query

dashboard_bp = Blueprint('dashboard', __name__)


@dashboard_bp.route('/')
@login_required
def index():
    return redirect(url_for('dashboard.dashboard'))


@dashboard_bp.route('/dashboard')
@login_required
def dashboard():
    role = session.get('role')
    user_id = session.get('user_id')

    if role == 'admin':
        # Admin dashboard stats
        total_students = execute_query("SELECT COUNT(*) AS cnt FROM users WHERE role='student'", fetch='one')['cnt']
        rooms_stats = execute_query(
            "SELECT status, COUNT(*) AS cnt FROM rooms GROUP BY status", 
        )
        room_map = {r['status']: r['cnt'] for r in (rooms_stats or [])}

        pending_complaints = execute_query(
            "SELECT COUNT(*) AS cnt FROM complaints WHERE status='open'", fetch='one'
        )['cnt']
        pending_leaves = execute_query(
            "SELECT COUNT(*) AS cnt FROM leaves WHERE status='pending'", fetch='one'
        )['cnt']
        upcoming_visitors = execute_query(
            "SELECT COUNT(*) AS cnt FROM visitors WHERE status='approved'", fetch='one'
        )['cnt']
        overdue_fees = execute_query(
            "SELECT COUNT(*) AS cnt FROM fees WHERE status='overdue'", fetch='one'
        )['cnt']
        recent_complaints = get_all_complaints()[:5]

        return render_template('dashboard_admin.html',
            total_students=total_students,
            room_map=room_map,
            pending_complaints=pending_complaints,
            pending_leaves=pending_leaves,
            upcoming_visitors=upcoming_visitors,
            overdue_fees=overdue_fees,
            recent_complaints=recent_complaints,
        )
    else:
        # Student dashboard
        room_info = get_student_room(user_id)
        fee_summary = get_fee_summary(user_id)
        complaints = get_student_complaints(user_id)
        active_complaints = [c for c in (complaints or []) if c['status'] in ('open','in_progress')]
        leaves = get_student_leaves(user_id)
        pending_leave = next((l for l in (leaves or []) if l['status'] == 'pending'), None)
        notices = get_active_notices()[:5]
        avg_rating = get_avg_rating()

        return render_template('dashboard_student.html',
            room_info=room_info,
            fee_summary=fee_summary,
            active_complaints_count=len(active_complaints),
            pending_leave=pending_leave,
            notices=notices,
            avg_rating=avg_rating,
        )
