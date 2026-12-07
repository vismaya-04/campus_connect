from flask import Blueprint, render_template, request, redirect, url_for, session, flash
from database import get_db
from werkzeug.utils import secure_filename
from config import Config
import os

lost_found_bp = Blueprint('lost_found', __name__)

ALLOWED_EXTENSIONS = {'png', 'jpg', 'jpeg', 'gif'}

def allowed_file(filename):
    return '.' in filename and filename.rsplit('.', 1)[1].lower() in ALLOWED_EXTENSIONS

@lost_found_bp.route('/lost-found')
def index():
    if 'user_id' not in session:
        flash('Please login first.', 'error')
        return redirect(url_for('auth.login'))
    db = get_db()
    items = db.execute('''
        SELECT lf.*, u.name as poster_name, u.email as poster_email
        FROM lost_found lf
        JOIN users u ON lf.user_id = u.id
        ORDER BY lf.created_at DESC
    ''').fetchall()
    db.close()
    return render_template('lost_found/index.html', items=items)

@lost_found_bp.route('/lost-found/post', methods=['POST'])
def post():
    if 'user_id' not in session:
        flash('Please login first.', 'error')
        return redirect(url_for('auth.login'))
    role = request.form['role']
    item_name = request.form['item_name'].strip()
    description = request.form['description'].strip()
    location = request.form['location'].strip()
    date = request.form['date']
    phone = request.form.get('phone', '').strip()
    if not all([role, item_name, description, location, date]):
        flash('All fields are required.', 'error')
        return redirect(url_for('lost_found.index'))
    image_path = None
    if 'image' in request.files:
        file = request.files['image']
        if file and file.filename != '' and allowed_file(file.filename):
            filename = secure_filename(file.filename)
            filename = f"{session['user_id']}_{filename}"
            file.save(os.path.join(Config.UPLOAD_FOLDER, filename))
            image_path = filename
    db = get_db()
    db.execute('''
        INSERT INTO lost_found (user_id, role, item_name, description, location, date, image_path, phone)
        VALUES (?, ?, ?, ?, ?, ?, ?, ?)
    ''', (session['user_id'], role, item_name, description, location, date, image_path, phone))
    db.commit()
    db.close()
    flash('Post submitted successfully!', 'success')
    return redirect(url_for('lost_found.index'))

@lost_found_bp.route('/lost-found/resolve/<int:item_id>', methods=['POST'])
def resolve(item_id):
    if 'user_id' not in session:
        flash('Please login first.', 'error')
        return redirect(url_for('auth.login'))
    db = get_db()
    item = db.execute('SELECT * FROM lost_found WHERE id = ?', (item_id,)).fetchone()
    if not item:
        flash('Item not found.', 'error')
        db.close()
        return redirect(url_for('lost_found.index'))
    if item['user_id'] != session['user_id'] and session['role'] != 'admin':
        flash('You are not authorized to do this.', 'error')
        db.close()
        return redirect(url_for('lost_found.index'))
    db.execute('UPDATE lost_found SET status = ? WHERE id = ?', ('resolved', item_id))
    db.commit()
    db.close()
    flash('Item marked as resolved!', 'success')
    return redirect(url_for('lost_found.index'))

@lost_found_bp.route('/lost-found/delete/<int:item_id>', methods=['POST'])
def delete(item_id):
    if 'user_id' not in session:
        flash('Please login first.', 'error')
        return redirect(url_for('auth.login'))
    db = get_db()
    item = db.execute('SELECT * FROM lost_found WHERE id = ?', (item_id,)).fetchone()
    if not item:
        flash('Item not found.', 'error')
        db.close()
        return redirect(url_for('lost_found.index'))
    if item['user_id'] != session['user_id'] and session['role'] != 'admin':
        flash('You are not authorized to do this.', 'error')
        db.close()
        return redirect(url_for('lost_found.index'))
    if item['image_path']:
        image_full_path = os.path.join(Config.UPLOAD_FOLDER, item['image_path'])
        if os.path.exists(image_full_path):
            os.remove(image_full_path)
    db.execute('DELETE FROM lost_found WHERE id = ?', (item_id,))
    db.commit()
    db.close()
    flash('Post deleted successfully!', 'success')
    return redirect(url_for('lost_found.index'))