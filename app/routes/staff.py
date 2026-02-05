from flask import Blueprint, render_template, redirect, url_for, flash, request
from flask_login import login_required, current_user
from functools import wraps
from app import db
from app.models import User, Trip, Booking
from datetime import datetime
from werkzeug.utils import secure_filename
import os

bp = Blueprint('staff', __name__, url_prefix='/staff')

def staff_required(f):
    """Decorator to require staff or admin role"""
    @wraps(f)
    @login_required
    def decorated_function(*args, **kwargs):
        if not current_user.is_staff():
            flash('الوصول مرفوض - مطلوب صلاحيات الموظف', 'danger')
            return redirect(url_for('main.index'))
        return f(*args, **kwargs)
    return decorated_function


@bp.route('/dashboard')
@staff_required
def dashboard():
    """Staff dashboard"""
    pending_bookings = Booking.query.filter_by(status='pending').order_by(Booking.booking_date.desc()).all()
    recent_bookings = Booking.query.order_by(Booking.booking_date.desc()).limit(15).all()
    active_trips = Trip.query.filter_by(is_active=True).order_by(Trip.start_date.asc()).all()
    
    stats = {
        'pending_count': len(pending_bookings),
        'total_bookings': Booking.query.count(),
        'active_trips': Trip.query.filter_by(is_active=True).count()
    }
    
    return render_template('staff/dashboard.html', 
                         pending_bookings=pending_bookings,
                         recent_bookings=recent_bookings,
                         active_trips=active_trips,
                         stats=stats)


@bp.route('/bookings')
@staff_required
def bookings():
    """View and manage bookings"""
    status_filter = request.args.get('status', 'all')
    
    query = Booking.query
    if status_filter != 'all':
        query = query.filter_by(status=status_filter)
    
    all_bookings = query.order_by(Booking.booking_date.desc()).all()
    
    return render_template('staff/bookings.html', bookings=all_bookings, current_status=status_filter)


@bp.route('/bookings/<int:booking_id>/update', methods=['POST'])
@staff_required
def update_booking(booking_id):
    """Update booking status"""
    booking = Booking.query.get_or_404(booking_id)
    new_status = request.form.get('status')
    admin_notes = request.form.get('admin_notes')
    
    old_status = booking.status
    booking.status = new_status
    booking.admin_notes = admin_notes
    booking.processed_by = current_user.id
    booking.updated_at = datetime.utcnow()
    
    # Update available seats
    if old_status == 'confirmed' and new_status in ['rejected', 'cancelled']:
        # Free up seats
        booking.trip.available_seats += booking.num_passengers
    elif old_status in ['pending', 'rejected', 'cancelled'] and new_status == 'confirmed':
        # Reserve seats
        if booking.trip.available_seats >= booking.num_passengers:
            booking.trip.available_seats -= booking.num_passengers
        else:
            flash('عدد المقاعد المتاحة غير كافي', 'danger')
            return redirect(url_for('staff.booking_detail', booking_id=booking.id))

    
    db.session.commit()
    
    flash(f'تم تحديث حالة الحجز إلى: {new_status}', 'success')
    return redirect(url_for('staff.booking_detail', booking_id=booking.id))



@bp.route('/trips')
@staff_required
def trips():
    """View trips"""
    all_trips = Trip.query.order_by(Trip.created_at.desc()).all()
    return render_template('staff/trips.html', trips=all_trips)


@bp.route('/trips/add', methods=['GET', 'POST'])
@staff_required
def add_trip():
    """Add new trip"""
    if request.method == 'POST':
        title = request.form.get('title')
        description = request.form.get('description')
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
        return redirect(url_for('staff.trips'))
    
    return render_template('staff/add_trip.html')

@bp.route('/bookings/<int:booking_id>')
@staff_required
def booking_detail(booking_id):
    booking = Booking.query.get_or_404(booking_id)
    return render_template('staff/booking_detail.html', booking=booking)


@bp.route('/customers/<int:user_id>')
@staff_required
def customer_detail(user_id):
    customer = User.query.get_or_404(user_id)
    return render_template('staff/customer_detail.html', customer=customer)

@bp.route('/bookings/add', methods=['GET', 'POST'])
@staff_required
def add_manual_booking():
    trips = Trip.query.filter_by(is_active=True).all()

    if request.method == 'POST':
        booking = Booking(
            customer_name=request.form['name'],
            customer_phone=request.form['phone'],
            customer_email=request.form['email'],
            trip_id=request.form['trip_id'],
            num_passengers=int(request.form['num_passengers']),
            total_price=float(request.form['total_price']),
            status='confirmed',
            created_by=current_user.id
        )

        # نقص المقاعد
        trip = Trip.query.get(booking.trip_id)
        if trip.available_seats < booking.num_passengers:
            flash('عدد المقاعد غير كافي', 'danger')
            return redirect(url_for('staff.add_manual_booking'))

        trip.available_seats -= booking.num_passengers

        db.session.add(booking)
        db.session.commit()

        flash('تم تسجيل الحجز بنجاح', 'success')
        return redirect(url_for('staff.bookings'))

    return render_template('staff/add_manual_booking.html', trips=trips)
