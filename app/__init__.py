from flask import Flask
import os
from config import Config
from app.extensions import db, login_manager
from werkzeug.security import generate_password_hash
from app.models import User  # فقط الكلاس، لا تستورد db من هنا

def create_app(config_class=Config):
    app = Flask(__name__)
    app.config.from_object(config_class)

    # Initialize extensions
    db.init_app(app)
    login_manager.init_app(app)
    login_manager.login_view = 'auth.login'
    login_manager.login_message = 'يرجى تسجيل الدخول للوصول إلى هذه الصفحة.'
    login_manager.login_message_category = 'info'

    # إنشاء مجلد التحميلات
    os.makedirs(app.config['UPLOAD_FOLDER'], exist_ok=True)

    # تسجيل Blueprints
    from app.routes import auth, main, admin, staff, bookings
    app.register_blueprint(auth.bp)
    app.register_blueprint(main.bp)
    app.register_blueprint(admin.bp)
    app.register_blueprint(staff.bp)
    app.register_blueprint(bookings.bp)

    # إنشاء قاعدة البيانات والأدمن الثابت
    with app.app_context():
        db.create_all()

        # إنشاء الأدمن الثابت إذا لم يكن موجود
        admin_email = "admin@example.com"
        admin_username = "admin"
        existing_admin = User.query.filter_by(role='admin').first()
        if not existing_admin:
            admin = User(
                username=admin_username,
                email=admin_email,
                role='admin',
                full_name='Admin'
            )
            admin.password_hash = generate_password_hash("Admin123!")  # كلمة المرور
            db.session.add(admin)
            db.session.commit()
            print("✅ حساب الأدمن الأساسي تم إنشاؤه.")
        else:
            print("⚠️ حساب الأدمن موجود مسبقًا.")

    return app
