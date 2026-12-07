from flask import Blueprint, render_template, request, redirect, url_for, session, flash
from database import get_db

blood_centre_bp = Blueprint('blood_centre', __name__)

@blood_centre_bp.route('/blood-centre')
def index():
    if 'user_id' not in session:
        flash('Please login first.', 'error')
        return redirect(url_for('auth.login'))
    db = get_db()
    requests = db.execute('''
        SELECT br.*, u.name as requester_name, u.email as requester_email,
               COUNT(d.id) as donor_count
        FROM blood_requests br
        JOIN users u ON br.requester_id = u.id
        LEFT JOIN donors d ON br.id = d.blood_request_id
        GROUP BY br.id
        ORDER BY br.created_at DESC
    ''').fetchall()
    my_request_donors = {}
    for req in requests:
        if req['requester_id'] == session['user_id']:
            donors = db.execute('''
                SELECT u.name, u.email, u.roll_id, d.phone, d.responded_at
                FROM donors d
                JOIN users u ON d.donor_user_id = u.id
                WHERE d.blood_request_id = ?
            ''', (req['id'],)).fetchall()
            my_request_donors[req['id']] = donors
    already_donated = db.execute(
        'SELECT blood_request_id FROM donors WHERE donor_user_id = ?',
        (session['user_id'],)
    ).fetchall()
    already_donated_ids = [d['blood_request_id'] for d in already_donated]
    db.close()
    return render_template('blood_centre/index.html',
                           requests=requests,
                           my_request_donors=my_request_donors,
                           already_donated_ids=already_donated_ids)

@blood_centre_bp.route('/blood-centre/post', methods=['POST'])
def post():
    if 'user_id' not in session:
        flash('Please login first.', 'error')
        return redirect(url_for('auth.login'))
    blood_group = request.form['blood_group']
    units = request.form['units']
    hospital = request.form['hospital'].strip()
    urgency = request.form['urgency']
    phone = request.form['phone'].strip()
    if not all([blood_group, units, hospital, urgency, phone]):
        flash('All fields are required.', 'error')
        return redirect(url_for('blood_centre.index'))
    db = get_db()
    db.execute('''
        INSERT INTO blood_requests (requester_id, blood_group, units, hospital, urgency, phone)
        VALUES (?, ?, ?, ?, ?, ?)
    ''', (session['user_id'], blood_group, int(units), hospital, urgency, phone))
    db.commit()
    db.close()
    flash('Blood request posted successfully!', 'success')
    return redirect(url_for('blood_centre.index'))

@blood_centre_bp.route('/blood-centre/donate/<int:request_id>', methods=['POST'])
def donate(request_id):
    if 'user_id' not in session:
        flash('Please login first.', 'error')
        return redirect(url_for('auth.login'))
    phone = request.form.get('phone', '').strip()
    if not phone:
        flash('Please provide your phone number.', 'error')
        return redirect(url_for('blood_centre.index'))
    db = get_db()
    blood_request = db.execute('SELECT * FROM blood_requests WHERE id = ?', (request_id,)).fetchone()
    if not blood_request:
        flash('Blood request not found.', 'error')
        db.close()
        return redirect(url_for('blood_centre.index'))
    if blood_request['requester_id'] == session['user_id']:
        flash('You cannot donate to your own request.', 'error')
        db.close()
        return redirect(url_for('blood_centre.index'))
    existing = db.execute('''
        SELECT * FROM donors WHERE blood_request_id = ? AND donor_user_id = ?
    ''', (request_id, session['user_id'])).fetchone()
    if existing:
        flash('You have already responded to this request.', 'error')
        db.close()
        return redirect(url_for('blood_centre.index'))
    db.execute('INSERT INTO donors (blood_request_id, donor_user_id, phone) VALUES (?, ?, ?)',
               (request_id, session['user_id'], phone))
    db.commit()
    db.close()
    flash('Thank you! Your response has been recorded.', 'success')
    return redirect(url_for('blood_centre.index'))

@blood_centre_bp.route('/blood-centre/close/<int:request_id>', methods=['POST'])
def close(request_id):
    if 'user_id' not in session:
        flash('Please login first.', 'error')
        return redirect(url_for('auth.login'))
    db = get_db()
    blood_request = db.execute('SELECT * FROM blood_requests WHERE id = ?', (request_id,)).fetchone()
    if not blood_request:
        flash('Request not found.', 'error')
        db.close()
        return redirect(url_for('blood_centre.index'))
    if blood_request['requester_id'] != session['user_id'] and session['role'] != 'admin':
        flash('You are not authorized to do this.', 'error')
        db.close()
        return redirect(url_for('blood_centre.index'))
    db.execute('UPDATE blood_requests SET status = ? WHERE id = ?', ('closed', request_id))
    db.commit()
    db.close()
    flash('Blood request closed successfully!', 'success')
    return redirect(url_for('blood_centre.index'))

@blood_centre_bp.route('/blood-centre/delete/<int:request_id>', methods=['POST'])
def delete(request_id):
    if 'user_id' not in session:
        flash('Please login first.', 'error')
        return redirect(url_for('auth.login'))
    db = get_db()
    blood_request = db.execute('SELECT * FROM blood_requests WHERE id = ?', (request_id,)).fetchone()
    if not blood_request:
        flash('Request not found.', 'error')
        db.close()
        return redirect(url_for('blood_centre.index'))
    if blood_request['requester_id'] != session['user_id'] and session['role'] != 'admin':
        flash('You are not authorized to do this.', 'error')
        db.close()
        return redirect(url_for('blood_centre.index'))
    db.execute('DELETE FROM donors WHERE blood_request_id = ?', (request_id,))
    db.execute('DELETE FROM blood_requests WHERE id = ?', (request_id,))
    db.commit()
    db.close()
    flash('Blood request deleted successfully!', 'success')
    return redirect(url_for('blood_centre.index'))