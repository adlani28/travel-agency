from datetime import datetime
from werkzeug.security import generate_password_hash, check_password_hash
from flask_login import UserMixin
from app.extensions import db, login_manager



@login_manager.user_loader
def load_user(user_id):
    return User.query.get(int(user_id))

def create_default_admin():
    from app import db
    if not User.query.filter_by(role='admin').first():
        admin = User(
            username='admin',
            email='admin@example.com',
            full_name='Administrator',
            role='admin'
        )
        admin.set_password('admin123')  # ضع كلمة مرور قوية لاحقًا
        db.session.add(admin)
        db.session.commit()
        print("Admin created: admin / admin123")

class User(UserMixin, db.Model):
    __tablename__ = 'users'
    
    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(80), unique=True, nullable=False, index=True)
    email = db.Column(db.String(120), unique=True, nullable=False, index=True)
    password_hash = db.Column(db.String(255), nullable=False)
    role = db.Column(db.String(20), nullable=False, default='customer')
    full_name = db.Column(db.String(120))
    phone = db.Column(db.String(20))
    address = db.Column(db.Text)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    is_active = db.Column(db.Boolean, default=True)

    # حجوزات الزبون
    bookings = db.relationship(
        'Booking',
        foreign_keys='Booking.user_id',
        lazy='dynamic',
        overlaps="customer"
    )

    # الرحلات التي أنشأها الموظف / الأدمن
    created_trips = db.relationship(
        'Trip',
        backref='creator',
        lazy='dynamic'
    )

    def set_password(self, password):
        self.password_hash = generate_password_hash(password)

    def check_password(self, password):
        return check_password_hash(self.password_hash, password)

    def is_admin(self):
        return self.role == 'admin'

    def is_staff(self):
        return self.role in ['admin', 'staff']



class Trip(db.Model):
    __tablename__ = 'trips'

    id = db.Column(db.Integer, primary_key=True)
    title = db.Column(db.String(200), nullable=False)
    description = db.Column(db.Text, nullable=False)
    trip_type = db.Column(db.String(20), nullable=False)
    destination = db.Column(db.String(100), nullable=False)
    price = db.Column(db.Float, nullable=False)
    start_date = db.Column(db.Date, nullable=False)
    end_date = db.Column(db.Date, nullable=False)
    hotel_name = db.Column(db.String(200))
    hotel_rating = db.Column(db.Integer) 
    available_seats = db.Column(db.Integer, default=0)
    image_url = db.Column(db.String(255)) 
    total_seats = db.Column(db.Integer, default=0)
    created_by = db.Column(db.Integer, db.ForeignKey('users.id'), nullable=False)

    # إضافات مهمة
    is_active = db.Column(db.Boolean, default=True)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    updated_at = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)

    bookings = db.relationship(
        'Booking',
        foreign_keys='Booking.trip_id',
        lazy='dynamic',
        overlaps="trip"
    )



class Booking(db.Model):
    __tablename__ = 'bookings'

    id = db.Column(db.Integer, primary_key=True)

    # زبون مسجل (اختياري)
    user_id = db.Column(db.Integer, db.ForeignKey('users.id'), nullable=True)

    # زبون غير مسجل
    customer_name = db.Column(db.String(150))
    customer_phone = db.Column(db.String(30))
    customer_email = db.Column(db.String(150))

    trip_id = db.Column(db.Integer, db.ForeignKey('trips.id'), nullable=False)

    num_passengers = db.Column(db.Integer, nullable=False, default=1)
    total_price = db.Column(db.Float)
    status = db.Column(db.String(20), default='pending')

    created_by = db.Column(db.Integer, db.ForeignKey('users.id'))
    booking_date = db.Column(db.DateTime, default=datetime.utcnow)

    # Relationships
    customer = db.relationship(
        'User',
        foreign_keys=[user_id],
        overlaps="bookings"
    )

    staff = db.relationship(
        'User',
        foreign_keys=[created_by]
    )

    trip = db.relationship(
        'Trip',
        foreign_keys=[trip_id],
        overlaps="bookings"
    )


