from flask import Blueprint, render_template, request, redirect, url_for, flash, session, jsonify
from routes.decorators import login_required, admin_required
from models.mess import get_weekly_menu, add_or_update_menu, submit_feedback, get_avg_rating
from datetime import date, timedelta

mess_bp = Blueprint('mess', __name__)

DAYS = ['Monday','Tuesday','Wednesday','Thursday','Friday','Saturday','Sunday']
MEALS = ['breakfast','lunch','snacks','dinner']


@mess_bp.route('/mess')
@login_required
def mess():
    today = date.today()
    week_start = today - timedelta(days=today.weekday())
    menu, ws = get_weekly_menu(week_start)
    avg_ratings = get_avg_rating()
    return render_template('mess.html', menu=menu, week_start=ws,
                           days=DAYS, meals=MEALS, avg_ratings=avg_ratings)


@mess_bp.route('/mess/feedback', methods=['POST'])
@login_required
def feedback():
    user_id = session['user_id']
    meal_type = request.form.get('meal_type')
    rating = int(request.form.get('rating', 3))
    comment = request.form.get('comment', '')
    submit_feedback(user_id, meal_type, rating, comment)
    return jsonify({'success': True, 'message': 'Feedback submitted!'})


@mess_bp.route('/admin/mess/menu', methods=['POST'])
@admin_required
def admin_menu():
    day = request.form.get('day_of_week')
    meal = request.form.get('meal_type')
    items = request.form.get('menu_items', '')
    week_start = request.form.get('week_start') or str(date.today() - timedelta(days=date.today().weekday()))
    add_or_update_menu(day, meal, items, week_start, session['user_id'])
    flash('Menu updated.', 'success')
    return redirect(url_for('mess.mess'))
