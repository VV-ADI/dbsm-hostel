from datetime import date, timedelta
from models.db import execute_query


def get_weekly_menu(week_start=None):
    if week_start is None:
        today = date.today()
        week_start = today - timedelta(days=today.weekday())  # Monday

    rows = execute_query(
        "SELECT * FROM mess_menu WHERE week_start=%s ORDER BY FIELD(day_of_week,'Monday','Tuesday','Wednesday','Thursday','Friday','Saturday','Sunday'), FIELD(meal_type,'breakfast','lunch','snacks','dinner')",
        (week_start,)
    )
    menu = {}
    for r in (rows or []):
        day = r['day_of_week']
        meal = r['meal_type']
        if day not in menu:
            menu[day] = {}
        menu[day][meal] = r['menu_items']
    return menu, week_start


def add_or_update_menu(day, meal, items, week_start, admin_id):
    execute_query(
        """INSERT INTO mess_menu (day_of_week, meal_type, menu_items, week_start, created_by)
           VALUES (%s,%s,%s,%s,%s)
           ON DUPLICATE KEY UPDATE menu_items=%s, created_by=%s""",
        (day, meal, items, week_start, admin_id, items, admin_id),
        fetch=None, commit=True
    )
    return True


def submit_feedback(user_id, meal_type, rating, comment):
    return execute_query(
        """INSERT INTO mess_feedback (user_id, meal_type, rating, comment)
           VALUES (%s,%s,%s,%s)""",
        (user_id, meal_type, rating, comment),
        fetch=None, commit=True
    )


def get_avg_rating(meal_type=None):
    if meal_type:
        row = execute_query(
            "SELECT ROUND(AVG(rating),1) AS avg_rating FROM mess_feedback WHERE meal_type=%s",
            (meal_type,), fetch='one'
        )
        return row['avg_rating'] if row else None
    rows = execute_query(
        "SELECT meal_type, ROUND(AVG(rating),1) AS avg_rating FROM mess_feedback GROUP BY meal_type"
    )
    return {r['meal_type']: r['avg_rating'] for r in (rows or [])}
