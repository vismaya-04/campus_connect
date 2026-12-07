from flask import Flask
from config import Config
from database import init_db
import os

app = Flask(__name__)
app.config.from_object(Config)

os.makedirs(app.config['UPLOAD_FOLDER'], exist_ok=True)

from routes.auth import auth_bp
from routes.lost_found import lost_found_bp
from routes.blood_centre import blood_centre_bp
from routes.campus_feed import campus_feed_bp
from routes.marketplace import marketplace_bp
from routes.admin import admin_bp

app.register_blueprint(auth_bp)
app.register_blueprint(lost_found_bp)
app.register_blueprint(blood_centre_bp)
app.register_blueprint(campus_feed_bp)
app.register_blueprint(marketplace_bp)
app.register_blueprint(admin_bp)

with app.app_context():
    init_db()

if __name__ == '__main__':
    app.run(debug=True)