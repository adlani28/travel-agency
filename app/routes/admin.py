from flask import Blueprint, render_template, redirect, url_for, flash, request
from flask_login import login_required, current_user
from functools import wraps
from app import db
from app.models import User, Trip, Booking
from datetime import datetime
from werkzeug.utils import secure_filename
import os

bp = Blueprint('admin', __name__, url_prefix='/admin')

def admin_required(f):
    """Decorator to require admin role"""
    @wraps(f)
    @login_required
    def decorated_function(*args, **kwargs):
        if not current_user.is_admin():
            flash('الوصول مرفوض - مطلوب صلاحيات المدير', 'danger')
            return redirect(url_for('main.index'))
        return f(*args, **kwargs)
    return decorated_function


@bp.route('/dashboard')
@admin_required
def dashboard():
    """Admin dashboard with statistics"""
    total_users = User.query.count()
    total_customers = User.query.filter_by(role='customer').count()
    total_staff = User.query.filter_by(role='staff').count()
    total_trips = Trip.query.count()
    active_trips = Trip.query.filter_by(is_active=True).count()
    total_bookings = Booking.query.count()
    pending_bookings = Booking.query.filter_by(status='pending').count()
    confirmed_bookings = Booking.query.filter_by(status='confirmed').count()
    
    # Recent bookings
    recent_bookings = Booking.query.order_by(Booking.booking_date.desc()).limit(10).all()
    
    stats = {
        'total_users': total_users,
        'total_customers': total_customers,
        'total_staff': total_staff,
        'total_trips': total_trips,
        'active_trips': active_trips,
        'total_bookings': total_bookings,
        'pending_bookings': pending_bookings,
        'confirmed_bookings': confirmed_bookings
    }
    
    return render_template('admin/dashboard.html', stats=stats, recent_bookings=recent_bookings)


@bp.route('/users')
@admin_required
def users():
    """Manage users"""
    all_users = User.query.order_by(User.created_at.desc()).all()
    return render_template('admin/users.html', users=all_users)


@bp.route('/users/add', methods=['GET', 'POST'])
@admin_required
def add_user():
    """Add new user (staff or customer)"""
    if request.method == 'POST':
        username = request.form.get('username')
        email = request.form.get('email')
        password = request.form.get('password')
        role = request.form.get('role')
        full_name = request.form.get('full_name')
        phone = request.form.get('phone')
        
        if User.query.filter_by(username=username).first():
            flash('اسم المستخدم موجود بالفعل', 'danger')
            return redirect(url_for('admin.add_user'))
        
        if User.query.filter_by(email=email).first():
            flash('البريد الإلكتروني مسجل بالفعل', 'danger')
            return redirect(url_for('admin.add_user'))
        
        user = User(
            username=username,
            email=email,
            role=role,
            full_name=full_name,
            phone=phone
        )
        user.set_password(password)
        
        db.session.add(user)
        db.session.commit()
        
        flash(f'تم إضافة المستخدم {username} بنجاح', 'success')
        return redirect(url_for('admin.users'))
    
    return render_template('admin/add_user.html')


@bp.route('/users/edit/<int:user_id>', methods=['GET', 'POST'])
@admin_required
def edit_user(user_id):
    """Edit user"""
    user = User.query.get_or_404(user_id)
    
    if request.method == 'POST':
        user.full_name = request.form.get('full_name')
        user.phone = request.form.get('phone')
        user.address = request.form.get('address')
        user.role = request.form.get('role')
        user.is_active = request.form.get('is_active') == 'on'
        
        new_password = request.form.get('new_password')
        if new_password:
            user.set_password(new_password)
        
        db.session.commit()
        flash('تم تحديث بيانات المستخدم بنجاح', 'success')
        return redirect(url_for('admin.users'))
    
    return render_template('admin/edit_user.html', user=user)


@bp.route('/users/delete/<int:user_id>', methods=['POST'])
@admin_required
def delete_user(user_id):
    """Delete user"""
    user = User.query.get_or_404(user_id)
    
    if user.id == current_user.id:
        flash('لا يمكنك حذف حسابك الخاص', 'danger')
        return redirect(url_for('admin.users'))
    
    db.session.delete(user)
    db.session.commit()
    
    flash('تم حذف المستخدم بنجاح', 'success')
    return redirect(url_for('admin.users'))


@bp.route('/trips')
@admin_required
def trips():
    """Manage trips"""
    all_trips = Trip.query.order_by(Trip.created_at.desc()).all()
    return render_template('admin/trips.html', trips=all_trips)


@bp.route('/trips/add', methods=['GET', 'POST'])
@admin_required
def add_trip():
    """Add new trip"""
    if request.method == 'POST':
        title = request.form.get('title')
        description = request.form.get('description') or ""
        trip_type = request.form.get('trip_type')
        destination = request.form.get('destination')
        price = float(request.form.get('price'))
        start_date = datetime.strptime(request.form.get('start_date'), '%Y-%m-%d').date()
        end_date = datetime.strptime(request.form.get('end_date'), '%Y-%m-%d').date()
        total_seats = int(request.form.get('total_seats'))
        hotel_name = request.form.get('hotel_name')
        hotel_rating = request.form.get('hotel_rating')
        
        # Handle image upload
        image_url = None
        if 'image' in request.files:
            file = request.files['image']
            if file and file.filename:
                filename = secure_filename(file.filename)
                timestamp = datetime.now().strftime('%Y%m%d%H%M%S')
                filename = f"{timestamp}_{filename}"
                filepath = os.path.join('app', 'static', 'uploads', filename)
                file.save(filepath)
                image_url = f"/static/uploads/{filename}"
        
        trip = Trip(
            title=title,
            description=description,
            trip_type=trip_type,
            destination=destination,
            price=price,
            start_date=start_date,
            end_date=end_date,
            total_seats=total_seats,
            available_seats=total_seats,
            hotel_name=hotel_name,
            hotel_rating=int(hotel_rating) if hotel_rating else None,
            image_url=image_url,
            created_by=current_user.id
        )
        
        db.session.add(trip)
        db.session.commit()
        
        flash('تم إضافة الرحلة بنجاح', 'success')
        return redirect(url_for('admin.trips'))
    
    return render_template('admin/add_trip.html')


@bp.route('/trips/edit/<int:trip_id>', methods=['GET', 'POST'])
@admin_required
def edit_trip(trip_id):
    """Edit trip"""
    trip = Trip.query.get_or_404(trip_id)
    
    if request.method == 'POST':
        trip.title = request.form.get('title')
        trip.description = request.form.get('description', trip.description)
        trip.trip_type = request.form.get('trip_type')
        trip.destination = request.form.get('destination')
        trip.price = float(request.form.get('price'))
        trip.start_date = datetime.strptime(request.form.get('start_date'), '%Y-%m-%d').date()
        trip.end_date = datetime.strptime(request.form.get('end_date'), '%Y-%m-%d').date()
        trip.total_seats = int(request.form.get('total_seats'))
        trip.hotel_name = request.form.get('hotel_name')
        trip.hotel_rating = request.form.get('hotel_rating')
        trip.is_active = request.form.get('is_active') == 'on'
        
        # Handle image upload
        if 'image' in request.files:
            file = request.files['image']
            if file and file.filename:
                filename = secure_filename(file.filename)
                timestamp = datetime.now().strftime('%Y%m%d%H%M%S')
                filename = f"{timestamp}_{filename}"
                filepath = os.path.join('app', 'static', 'uploads', filename)
                file.save(filepath)
                trip.image_url = f"/static/uploads/{filename}"
        
        trip.updated_at = datetime.utcnow()
        db.session.commit()
        
        flash('تم تحديث الرحلة بنجاح', 'success')
        return redirect(url_for('admin.trips'))
    
    return render_template('admin/edit_trip.html', trip=trip)


@bp.route('/trips/delete/<int:trip_id>', methods=['POST'])
@admin_required
def delete_trip(trip_id):
    """Delete trip"""
    trip = Trip.query.get_or_404(trip_id)
    
    # Check if there are confirmed bookings
    confirmed_bookings = Booking.query.filter_by(trip_id=trip_id, status='confirmed').count()
    if confirmed_bookings > 0:
        flash('لا يمكن حذف الرحلة لوجود حجوزات مؤكدة', 'danger')
        return redirect(url_for('admin.trips'))
    
    db.session.delete(trip)
    db.session.commit()
    
    flash('تم حذف الرحلة بنجاح', 'success')
    return redirect(url_for('admin.trips'))


@bp.route('/bookings')
@admin_required
def bookings():
    """Manage all bookings"""
    status_filter = request.args.get('status', 'all')
    
    query = Booking.query
    if status_filter != 'all':
        query = query.filter_by(status=status_filter)
    
    all_bookings = query.order_by(Booking.booking_date.desc()).all()
    
    return render_template('admin/bookings.html', bookings=all_bookings, current_status=status_filter)
