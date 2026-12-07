
from flask import Blueprint, render_template, request, redirect, url_for, session, flash
from database import get_db
from werkzeug.utils import secure_filename
from config import Config
from datetime import datetime, timezone, timedelta
import os

campus_feed_bp = Blueprint('campus_feed', __name__)

ALLOWED_EXTENSIONS = {'png', 'jpg', 'jpeg', 'gif'}


def allowed_file(filename):
    return '.' in filename and filename.rsplit('.', 1)[1].lower() in ALLOWED_EXTENSIONS


@campus_feed_bp.route('/campus-feed')
def index():
    if 'user_id' not in session:
        flash('Please login first.', 'error')
        return redirect(url_for('auth.login'))

    db = get_db()

    posts = db.execute('''
        SELECT cf.*, u.name as admin_name
        FROM campus_feed cf
        JOIN users u ON cf.admin_id = u.id
        ORDER BY cf.created_at DESC
    ''').fetchall()

    db.close()

    return render_template('campus_feed/index.html', posts=posts)


@campus_feed_bp.route('/campus-feed/post', methods=['POST'])
def post():
    if 'user_id' not in session:
        flash('Please login first.', 'error')
        return redirect(url_for('auth.login'))

    if session['role'] != 'admin':
        flash('Only admins can post here.', 'error')
        return redirect(url_for('campus_feed.index'))

    post_type = request.form['type']
    title = request.form['title'].strip()
    body = request.form['body'].strip()
    event_date = request.form.get('event_date') or None

    if not all([post_type, title, body]):
        flash('All fields are required.', 'error')
        return redirect(url_for('campus_feed.index'))

    image_path = None

    if 'image' in request.files:
        file = request.files['image']

        if file and file.filename != '' and allowed_file(file.filename):
            filename = secure_filename(file.filename)
            filename = f"feed_{session['user_id']}_{filename}"

            file.save(os.path.join(Config.UPLOAD_FOLDER, filename))
            image_path = filename

    # Generate current Indian Standard Time (IST)
    ist = timezone(timedelta(hours=5, minutes=30))
    created_at = datetime.now(ist).strftime('%Y-%m-%d %H:%M:%S')

    db = get_db()

    db.execute('''
        INSERT INTO campus_feed
        (admin_id, type, title, body, event_date, image_path, created_at)
        VALUES (?, ?, ?, ?, ?, ?, ?)
    ''', (
        session['user_id'],
        post_type,
        title,
        body,
        event_date,
        image_path,
        created_at
    ))

    db.commit()
    db.close()

    flash('Post published successfully!', 'success')

    return redirect(url_for('campus_feed.index'))


@campus_feed_bp.route('/campus-feed/delete/<int:post_id>', methods=['POST'])
def delete(post_id):
    if 'user_id' not in session:
        flash('Please login first.', 'error')
        return redirect(url_for('auth.login'))

    if session['role'] != 'admin':
        flash('Only admins can delete posts.', 'error')
        return redirect(url_for('campus_feed.index'))

    db = get_db()

    post = db.execute(
        'SELECT * FROM campus_feed WHERE id = ?',
        (post_id,)
    ).fetchone()

    if post and post['image_path']:
        image_full_path = os.path.join(Config.UPLOAD_FOLDER, post['image_path'])

        if os.path.exists(image_full_path):
            os.remove(image_full_path)

    db.execute('DELETE FROM campus_feed WHERE id = ?', (post_id,))

    db.commit()
    db.close()

    flash('Post deleted.', 'success')

    return redirect(url_for('campus_feed.index'))
