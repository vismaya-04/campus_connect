from flask import Blueprint, render_template, request, redirect, url_for, session, flash
from database import get_db
from werkzeug.utils import secure_filename
from config import Config
import os

marketplace_bp = Blueprint('marketplace', __name__)

ALLOWED_EXTENSIONS = {'png', 'jpg', 'jpeg', 'gif'}

def allowed_file(filename):
    return '.' in filename and filename.rsplit('.', 1)[1].lower() in ALLOWED_EXTENSIONS

@marketplace_bp.route('/marketplace')
def index():
    if 'user_id' not in session:
        flash('Please login first.', 'error')
        return redirect(url_for('auth.login'))
    db = get_db()
    items = db.execute('''
        SELECT m.*, u.name as seller_name, u.email as seller_email, u.roll_id as seller_roll
        FROM marketplace m
        JOIN users u ON m.seller_id = u.id
        ORDER BY m.created_at DESC
    ''').fetchall()
    db.close()
    return render_template('marketplace/index.html', items=items)

@marketplace_bp.route('/marketplace/post', methods=['POST'])
def post():
    if 'user_id' not in session:
        flash('Please login first.', 'error')
        return redirect(url_for('auth.login'))
    title = request.form['title'].strip()
    description = request.form['description'].strip()
    price = request.form['price']
    category = request.form['category']
    condition = request.form['condition']
    phone = request.form.get('phone', '').strip()
    if not all([title, description, price, category, condition]):
        flash('All fields are required.', 'error')
        return redirect(url_for('marketplace.index'))
    image_path = None
    if 'image' in request.files:
        file = request.files['image']
        if file and file.filename != '' and allowed_file(file.filename):
            filename = secure_filename(file.filename)
            filename = f"market_{session['user_id']}_{filename}"
            file.save(os.path.join(Config.UPLOAD_FOLDER, filename))
            image_path = filename
    db = get_db()
    db.execute('''
        INSERT INTO marketplace (seller_id, title, description, price, category, condition, image_path, phone)
        VALUES (?, ?, ?, ?, ?, ?, ?, ?)
    ''', (session['user_id'], title, description, float(price), category, condition, image_path, phone))
    db.commit()
    db.close()
    flash('Item listed successfully!', 'success')
    return redirect(url_for('marketplace.index'))

@marketplace_bp.route('/marketplace/sold/<int:item_id>', methods=['POST'])
def mark_sold(item_id):
    if 'user_id' not in session:
        flash('Please login first.', 'error')
        return redirect(url_for('auth.login'))
    db = get_db()
    item = db.execute('SELECT * FROM marketplace WHERE id = ?', (item_id,)).fetchone()
    if not item:
        flash('Item not found.', 'error')
        db.close()
        return redirect(url_for('marketplace.index'))
    if item['seller_id'] != session['user_id'] and session['role'] != 'admin':
        flash('You are not authorized to do this.', 'error')
        db.close()
        return redirect(url_for('marketplace.index'))
    db.execute('UPDATE marketplace SET status = ? WHERE id = ?', ('sold', item_id))
    db.commit()
    db.close()
    flash('Item marked as sold!', 'success')
    return redirect(url_for('marketplace.index'))

@marketplace_bp.route('/marketplace/delete/<int:item_id>', methods=['POST'])
def delete(item_id):
    if 'user_id' not in session:
        flash('Please login first.', 'error')
        return redirect(url_for('auth.login'))
    db = get_db()
    item = db.execute('SELECT * FROM marketplace WHERE id = ?', (item_id,)).fetchone()
    if not item:
        flash('Item not found.', 'error')
        db.close()
        return redirect(url_for('marketplace.index'))
    if item['seller_id'] != session['user_id'] and session['role'] != 'admin':
        flash('You are not authorized to do this.', 'error')
        db.close()
        return redirect(url_for('marketplace.index'))
    if item['image_path']:
        image_full_path = os.path.join(Config.UPLOAD_FOLDER, item['image_path'])
        if os.path.exists(image_full_path):
            os.remove(image_full_path)
    db.execute('DELETE FROM marketplace WHERE id = ?', (item_id,))
    db.commit()
    db.close()
    flash('Item deleted successfully!', 'success')
    return redirect(url_for('marketplace.index'))