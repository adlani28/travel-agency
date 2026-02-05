# 🌍 Travel Agency Management System
## نظام إدارة وكالة السفر

A comprehensive web-based Travel Agency Management System built with Python Flask, featuring modern Arabic RTL design, role-based access control, and complete trip and booking management.

---

## ✨ Features

### 🔐 User Roles & Permissions

#### 1. **Administrator (Super Admin)**
- Full system control
- Manage all trips (Hajj, Umrah, Tourism)
- Manage all users (staff and customers)
- View and manage all bookings
- Change booking status
- View reports and statistics
- Manage website content

#### 2. **Staff (Agency Employees)**
- View and manage customer bookings
- Confirm, reject, or update booking status
- Add and update trip information
- Add new customers manually
- View customer information

#### 3. **Customer (Client)**
- Create account and login
- Browse available trips
- View trip details
- Submit booking requests online
- Track booking status
- View personal profile and booking history
- Contact the agency

---

## 🚀 Main Features

### 📍 Trip & Program Management
- Add, edit, and delete trips
- Manage Umrah and Hajj programs
- Manage available seats
- Upload images and descriptions
- Filter by trip type (Tourism, Hajj, Umrah)

### 🎫 Booking System
- Online booking request system
- Automatic booking status management
- Admin and staff approval system
- Booking history for each customer
- Real-time seat availability

### 👥 User Management
- Secure registration and login
- Role-based access control
- Profile management
- Password encryption

### 📊 Dashboard
- Separate dashboards for admin, staff, and customers
- Real-time statistics and summaries
- Recent bookings overview

---

## 🛠️ Technology Stack

- **Backend**: Python 3.x, Flask
- **Database**: SQLite (easily upgradeable to PostgreSQL/MySQL)
- **ORM**: SQLAlchemy
- **Authentication**: Flask-Login
- **Frontend**: HTML5, CSS3, Bootstrap 5 RTL
- **Icons**: Font Awesome 6
- **Fonts**: Cairo (Google Fonts for Arabic)

---

## 📦 Installation

### Prerequisites
- Python 3.8 or higher
- pip (Python package manager)

### Setup Instructions

1. **Clone or navigate to the project directory**
   ```bash
   cd "c:\Users\DOLI\Desktop\antigravity\panel agence"
   ```

2. **Create a virtual environment**
   ```bash
   python -m venv venv
   ```

3. **Activate the virtual environment**
   - Windows:
     ```bash
     venv\Scripts\activate
     ```
   - Linux/Mac:
     ```bash
     source venv/bin/activate
     ```

4. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

5. **Initialize the database with sample data**
   ```bash
   python init_db.py
   ```

6. **Run the application**
   ```bash
   python run.py
   ```

7. **Access the application**
   - Open your browser and go to: `http://localhost:5000`

---

## 🔑 Default Login Credentials

### Administrator
- **Email**: `admin@travelagency.dz`
- **Password**: `admin123`

### Staff
- **Email**: `staff1@travelagency.dz`
- **Password**: `staff123`

### Customer
- **Email**: `customer1@example.com`
- **Password**: `customer123`

---

## 📁 Project Structure

```
panel agence/
├── app/
│   ├── __init__.py          # App factory
│   ├── models.py            # Database models
│   ├── routes/              # Blueprints
│   │   ├── auth.py          # Authentication routes
│   │   ├── admin.py         # Admin routes
│   │   ├── staff.py         # Staff routes
│   │   ├── main.py          # Public/Customer routes
│   │   └── bookings.py      # Booking logic
│   ├── static/
│   │   ├── css/
│   │   │   └── style.css    # Custom RTL styles
│   │   └── uploads/         # Trip images
│   └── templates/
│       ├── base.html        # Base template
│       ├── auth/            # Login/Register templates
│       ├── admin/           # Admin dashboard templates
│       ├── staff/           # Staff dashboard templates
│       ├── customer/        # Customer dashboard
│       ├── public/          # Public pages
│       └── bookings/        # Booking templates
├── config.py                # Configuration
├── run.py                   # Application entry point
├── init_db.py               # Database initialization script
├── requirements.txt         # Python dependencies
└── README.md                # This file
```

---

## 🎨 Design Features

- **Modern Arabic RTL Design**: Fully supports right-to-left layout
- **Responsive**: Works on desktop, tablet, and mobile devices
- **Beautiful Gradients**: Modern color schemes and smooth transitions
- **Glassmorphism Effects**: Premium UI elements
- **Smooth Animations**: Enhanced user experience
- **Bootstrap 5 RTL**: Professional and consistent design

---

## 📊 Database Models

### User
- id, username, email, password_hash
- role (admin, staff, customer)
- full_name, phone, address
- created_at, is_active

### Trip
- id, title, description, trip_type
- destination, price
- start_date, end_date
- available_seats, total_seats
- hotel_name, hotel_rating
- image_url, is_active
- created_by, created_at, updated_at

### Booking
- id, user_id, trip_id
- status (pending, confirmed, rejected, cancelled)
- num_passengers, total_price
- special_requests, admin_notes
- booking_date, updated_at
- processed_by

---

## 🔄 Workflow

### Customer Booking Flow
1. Customer browses available trips
2. Selects a trip and views details
3. Submits booking request
4. Booking status: **Pending**
5. Staff/Admin reviews and approves/rejects
6. Customer receives confirmation
7. Booking status: **Confirmed** or **Rejected**

### Admin/Staff Management Flow
1. Login to dashboard
2. View pending bookings
3. Review booking details
4. Approve or reject with notes
5. Manage trips and availability
6. View statistics and reports

---

## 🌐 Language Support

- **Primary**: Arabic (العربية)
- **Future**: French and English support can be added

---

## 🔒 Security Features

- Password hashing using Werkzeug
- Role-based access control
- CSRF protection (Flask built-in)
- Session management
- Input validation

---

## 📝 Future Enhancements

- [ ] Online payment integration
- [ ] Email notifications
- [ ] SMS notifications
- [ ] Advanced reporting and analytics
- [ ] Multi-language support
- [ ] Export bookings to PDF/Excel
- [ ] Customer reviews and ratings
- [ ] Flight and hotel API integration

---

## 🐛 Troubleshooting

### Database Issues
If you encounter database errors, reinitialize:
```bash
python init_db.py
```

### Port Already in Use
Change the port in `run.py`:
```python
app.run(debug=True, host='0.0.0.0', port=5001)
```

### Missing Dependencies
Reinstall requirements:
```bash
pip install -r requirements.txt --upgrade
```

---

## 👨‍💻 Development

### Running in Debug Mode
The application runs in debug mode by default. For production:
1. Set `FLASK_ENV=production` in `.env`
2. Change `debug=False` in `run.py`
3. Use a production WSGI server (Gunicorn, uWSGI)

### Adding New Features
1. Create routes in appropriate blueprint
2. Create corresponding templates
3. Update models if needed
4. Test thoroughly

---

## 📄 License

This project is created for educational and commercial purposes.

---

## 📞 Support

For questions or support, contact the development team.

---

## 🙏 Acknowledgments

- Flask Framework
- Bootstrap 5
- Font Awesome
- Google Fonts (Cairo)

---

**Made with ❤️ for Travel Agencies**
