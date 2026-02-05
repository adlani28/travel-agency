from flask import Blueprint, render_template, redirect, url_for, flash, request
from flask_login import login_required, current_user
from app import db
from app.models import Trip, Booking
from datetime import datetime

bp = Blueprint('bookings', __name__, url_prefix='/bookings')

@bp.route('/create/<int:trip_id>', methods=['GET', 'POST'])
@login_required
def create(trip_id):
    """Create a new booking"""
    trip = Trip.query.get_or_404(trip_id)
    
    if not trip.is_available:
        flash('عذراً، هذه الرحلة غير متاحة للحجز حالياً', 'warning')
        return redirect(url_for('main.trip_detail', trip_id=trip_id))
    
    if request.method == 'POST':
        num_passengers = int(request.form.get('num_passengers', 1))
        special_requests = request.form.get('special_requests', '')
        
        # Validate available seats
        if num_passengers > trip.available_seats:
            flash(f'عدد المقاعد المتاحة: {trip.available_seats} فقط', 'danger')
            return redirect(url_for('bookings.create', trip_id=trip_id))
        
        # Calculate total price
        total_price = trip.price * num_passengers
        
        # Create booking
        booking = Booking(
            user_id=current_user.id,
            trip_id=trip_id,
            num_passengers=num_passengers,
            total_price=total_price,
            special_requests=special_requests,
            status='pending'
        )
        
        db.session.add(booking)
        db.session.commit()
        
        flash('تم إرسال طلب الحجز بنجاح! سيتم مراجعته قريباً', 'success')
        return redirect(url_for('main.customer_dashboard'))
    
    return render_template('bookings/create.html', trip=trip)


@bp.route('/<int:booking_id>')
@login_required
def detail(booking_id):
    """View booking details"""
    booking = Booking.query.get_or_404(booking_id)
    
    # Check authorization
    if current_user.role == 'customer' and booking.user_id != current_user.id:
        flash('الوصول مرفوض', 'danger')
        return redirect(url_for('main.index'))
    
    return render_template('bookings/detail.html', booking=booking)


@bp.route('/<int:booking_id>/cancel', methods=['POST'])
@login_required
def cancel(booking_id):
    """Cancel a booking"""
    booking = Booking.query.get_or_404(booking_id)
    
    # Check authorization
    if current_user.role == 'customer' and booking.user_id != current_user.id:
        flash('الوصول مرفوض', 'danger')
        return redirect(url_for('main.index'))
    
    if booking.status == 'confirmed':
        # Free up seats
        booking.trip.available_seats += booking.num_passengers
    
    booking.status = 'cancelled'
    booking.updated_at = datetime.utcnow()
    
    db.session.commit()
    
    flash('تم إلغاء الحجز بنجاح', 'info')
    return redirect(url_for('main.customer_dashboard'))
