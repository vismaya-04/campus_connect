from flask import Blueprint, render_template, request, redirect, url_for, session, flash
from database import get_db

admin_bp = Blueprint('admin', __name__)

@admin_bp.route('/admin')
def index():
    if 'user_id' not in session:
        flash('Please login first.', 'error')
        return redirect(url_for('auth.login'))
    if session['role'] != 'admin':
        flash('Access denied.', 'error')
        return redirect(url_for('auth.dashboard'))
    db = get_db()
    users = db.execute('SELECT * FROM users ORDER BY created_at DESC').fetchall()
    stats = {
        'total_users': db.execute('SELECT COUNT(*) as c FROM users').fetchone()['c'],
        'total_lost_found': db.execute('SELECT COUNT(*) as c FROM lost_found').fetchone()['c'],
        'total_blood_requests': db.execute('SELECT COUNT(*) as c FROM blood_requests').fetchone()['c'],
        'total_marketplace': db.execute('SELECT COUNT(*) as c FROM marketplace').fetchone()['c'],
        'total_feed': db.execute('SELECT COUNT(*) as c FROM campus_feed').fetchone()['c'],
    }
    db.close()
    return render_template('admin/index.html', users=users, stats=stats)

@admin_bp.route('/admin/delete-user/<int:user_id>', methods=['POST'])
def delete_user(user_id):
    if 'user_id' not in session:
        flash('Please login first.', 'error')
        return redirect(url_for('auth.login'))
    if session['role'] != 'admin':
        flash('Access denied.', 'error')
        return redirect(url_for('auth.dashboard'))
    if user_id == session['user_id']:
        flash('You cannot delete your own account.', 'error')
        return redirect(url_for('admin.index'))
    db = get_db()
    db.execute('DELETE FROM users WHERE id = ?', (user_id,))
    db.commit()
    db.close()
    flash('User deleted successfully.', 'success')
    return redirect(url_for('admin.index'))
