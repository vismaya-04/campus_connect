from flask import Blueprint, render_template, request, redirect, url_for, session, flash
from database import get_db
from config import Config
import bcrypt

auth_bp = Blueprint('auth', __name__)

@auth_bp.route('/')
def index():
    if 'user_id' in session:
        return redirect(url_for('auth.dashboard'))
    return redirect(url_for('auth.login'))

@auth_bp.route('/register', methods=['GET', 'POST'])
def register():
    if 'user_id' in session:
        return redirect(url_for('auth.dashboard'))
    if request.method == 'POST':
        name = request.form['name'].strip()
        roll_id = request.form['roll_id'].strip()
        email = request.form['email'].strip()
        password = request.form['password'].strip()
        secret_key = request.form.get('secret_key', '').strip()

        if not all([name, roll_id, email, password]):
            flash('All fields are required.', 'error')
            return redirect(url_for('auth.register'))

        role = 'user'
        if secret_key:
            if secret_key == Config.ADMIN_SECRET_KEY:
                role = 'admin'
            else:
                flash('Invalid admin secret key.', 'error')
                return redirect(url_for('auth.register'))

        hashed = bcrypt.hashpw(password.encode('utf-8'), bcrypt.gensalt())
        db = get_db()
        try:
            db.execute(
                'INSERT INTO users (name, roll_id, email, password, role) VALUES (?, ?, ?, ?, ?)',
                (name, roll_id, email, hashed.decode('utf-8'), role)
            )
            db.commit()
            if role == 'admin':
                flash('Admin account created! Please login.', 'success')
            else:
                flash('Registration successful! Please login.', 'success')
            return redirect(url_for('auth.login'))
        except Exception:
            flash('Roll ID or Email already exists.', 'error')
            return redirect(url_for('auth.register'))
        finally:
            db.close()
    return render_template('auth/register.html')

@auth_bp.route('/login', methods=['GET', 'POST'])
def login():
    if 'user_id' in session:
        return redirect(url_for('auth.dashboard'))
    if request.method == 'POST':
        roll_id = request.form['roll_id'].strip()
        password = request.form['password'].strip()
        if not all([roll_id, password]):
            flash('All fields are required.', 'error')
            return redirect(url_for('auth.login'))
        db = get_db()
        user = db.execute('SELECT * FROM users WHERE roll_id = ?', (roll_id,)).fetchone()
        db.close()
        if user and bcrypt.checkpw(password.encode('utf-8'), user['password'].encode('utf-8')):
            session['user_id'] = user['id']
            session['user_name'] = user['name']
            session['role'] = user['role']
            flash(f'Welcome back, {user["name"]}!', 'success')
            return redirect(url_for('auth.dashboard'))
        else:
            flash('Invalid Roll ID or password.', 'error')
            return redirect(url_for('auth.login'))
    return render_template('auth/login.html')

@auth_bp.route('/dashboard')
def dashboard():
    if 'user_id' not in session:
        flash('Please login first.', 'error')
        return redirect(url_for('auth.login'))
    db = get_db()
    counts = {
        'lost_found': db.execute("SELECT COUNT(*) AS c FROM lost_found WHERE status = 'open'").fetchone()['c'],
        'blood': db.execute("SELECT COUNT(*) AS c FROM blood_requests WHERE status = 'open'").fetchone()['c'],
        'feed': db.execute("SELECT COUNT(*) AS c FROM campus_feed").fetchone()['c'],
        'market': db.execute("SELECT COUNT(*) AS c FROM marketplace WHERE status = 'available'").fetchone()['c'],
    }
    db.close()
    return render_template('auth/dashboard.html', counts=counts)

@auth_bp.route('/logout')
def logout():
    session.clear()
    flash('Logged out successfully.', 'success')
    return redirect(url_for('auth.login'))