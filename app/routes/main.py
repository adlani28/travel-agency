from flask import Blueprint, render_template, redirect, url_for, flash, request
from flask_login import login_required, current_user
from functools import wraps
from app import db
from app.models import User, Trip, Booking
from datetime import datetime

bp = Blueprint('main', __name__)

def customer_required(f):
    """Decorator to require customer role"""
    @wraps(f)
    @login_required
    def decorated_function(*args, **kwargs):
        if current_user.role != 'customer':
            flash('الوصول مرفوض', 'danger')
            return redirect(url_for('main.index'))
        return f(*args, **kwargs)
    return decorated_function


@bp.route('/')
def index():
    """Public homepage"""
    # Get featured trips
    featured_trips = Trip.query.filter_by(is_active=True).order_by(Trip.created_at.desc()).limit(6).all()
    return render_template('public/index.html', trips=featured_trips)


@bp.route('/trips')
def trips():
    """Browse all trips"""
    trip_type = request.args.get('type', 'all')
    
    query = Trip.query.filter_by(is_active=True)
    
    if trip_type != 'all':
        query = query.filter_by(trip_type=trip_type)
    
    all_trips = query.order_by(Trip.start_date.asc()).all()
    
    return render_template('public/trips.html', trips=all_trips, current_type=trip_type)


@bp.route('/trip/<int:trip_id>')
def trip_detail(trip_id):
    """Trip detail page"""
    trip = Trip.query.get_or_404(trip_id)
    return render_template('public/trip_detail.html', trip=trip)


@bp.route('/about')
def about():
    """About page"""
    return render_template('public/about.html')


@bp.route('/contact')
def contact():
    """Contact page"""
    return render_template('public/contact.html')


@bp.route('/dashboard/customer')
@customer_required
def customer_dashboard():
    """Customer dashboard"""
    bookings = Booking.query.filter_by(user_id=current_user.id).order_by(Booking.booking_date.desc()).all()
    return render_template('customer/dashboard.html', bookings=bookings)


@bp.route('/profile', methods=['GET', 'POST'])
@login_required
def profile():
    """User profile page"""
    if request.method == 'POST':
        current_user.full_name = request.form.get('full_name')
        current_user.phone = request.form.get('phone')
        current_user.address = request.form.get('address')
        
        # Update password if provided
        new_password = request.form.get('new_password')
        if new_password:
            current_user.set_password(new_password)
        
        db.session.commit()
        flash('تم تحديث الملف الشخصي بنجاح', 'success')
        return redirect(url_for('main.profile'))
    
    return render_template('profile.html')
