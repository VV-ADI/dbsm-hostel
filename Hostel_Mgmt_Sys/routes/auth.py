from flask import Blueprint, render_template, request, redirect, url_for, flash, session
from models.user import create_user, get_user_by_email, verify_password, get_user_by_id
from models.allocation import allocate_room
from models.fee import create_fee_records

auth_bp = Blueprint('auth', __name__)


@auth_bp.route('/login', methods=['GET', 'POST'])
def login():
    if 'user_id' in session:
        return redirect(url_for('dashboard.index'))
    if request.method == 'POST':
        email = request.form.get('email', '').strip().lower()
        password = request.form.get('password', '')
        user = get_user_by_email(email)
        if user and verify_password(user['password_hash'], password):
            session['user_id']    = user['user_id']
            session['user_name']  = user['full_name']
            session['user_email'] = user['email']
            session['role']       = user['role']
            flash(f"Welcome back, {user['full_name']}!", 'success')
            return redirect(url_for('dashboard.index'))
        flash('Invalid email or password.', 'danger')
    return render_template('login.html')


@auth_bp.route('/register', methods=['GET', 'POST'])
def register():
    if 'user_id' in session:
        return redirect(url_for('dashboard.index'))
    if request.method == 'POST':
        f = request.form
        # basic validation
        if f.get('password') != f.get('confirm_password'):
            flash('Passwords do not match.', 'danger')
            return render_template('register.html', form=f)

        existing = get_user_by_email(f.get('email', '').strip().lower())
        if existing:
            flash('Email already registered.', 'danger')
            return render_template('register.html', form=f)

        try:
            user_id = create_user(
                full_name=f.get('full_name', '').strip(),
                email=f.get('email', '').strip().lower(),
                password=f.get('password'),
                phone=f.get('phone', '').strip(),
                gender=f.get('gender'),
                department=f.get('department', '').strip(),
                year=int(f.get('year_of_study', 1)),
                room_pref=f.get('room_pref_type', 'double'),
                id_proof_type=f.get('id_proof_type', '').strip(),
                id_proof_number=f.get('id_proof_number', '').strip(),
                emergency_contact=f.get('emergency_contact', '').strip(),
            )

            # Auto-allocate room
            status_code, room_id, message = allocate_room(
                user_id,
                f.get('gender'),
                f.get('room_pref_type', 'double'),
                allocated_by=None
            )

            if status_code == 0 and room_id:
                create_fee_records(user_id, room_id)
                flash('Registration successful! Room allocated. Please log in.', 'success')
            elif status_code == 1:
                flash('Registration successful! (Note: room already allocated).', 'success')
            else:
                flash(f'Registration successful, but room allocation failed: {message}. An admin will assign your room.', 'warning')

            return redirect(url_for('auth.login'))

        except Exception as e:
            flash(f'Registration failed: {e}', 'danger')
            return render_template('register.html', form=f)

    return render_template('register.html', form={})


@auth_bp.route('/logout')
def logout():
    session.clear()
    flash('You have been logged out.', 'info')
    return redirect(url_for('auth.login'))
