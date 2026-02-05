"""
Database Initialization Script
Creates tables and populates with sample data
"""

from app import create_app, db
from app.models import User, Trip, Booking
from datetime import datetime, timedelta

def init_database():
    """Initialize database with sample data"""
    app = create_app()
    
    with app.app_context():
        # Drop all tables and recreate
        print("Creating database tables...")
        db.drop_all()
        db.create_all()
        
        # Create Admin User
        print("Creating admin user...")
        admin = User(
            username='admin',
            email='admin@travelagency.dz',
            full_name='مدير النظام',
            phone='+213 555 000 001',
            role='admin',
            is_active=True
        )
        admin.set_password('admin123')
        db.session.add(admin)
        
        # Create Staff Users
        print("Creating staff users...")
        staff1 = User(
            username='staff1',
            email='staff1@travelagency.dz',
            full_name='أحمد بن محمد',
            phone='+213 555 000 002',
            role='staff',
            is_active=True
        )
        staff1.set_password('staff123')
        db.session.add(staff1)
        
        staff2 = User(
            username='staff2',
            email='staff2@travelagency.dz',
            full_name='فاطمة الزهراء',
            phone='+213 555 000 003',
            role='staff',
            is_active=True
        )
        staff2.set_password('staff123')
        db.session.add(staff2)
        
        # Create Customer Users
        print("Creating customer users...")
        customers = [
            {
                'username': 'customer1',
                'email': 'customer1@example.com',
                'full_name': 'محمد علي',
                'phone': '+213 555 100 001',
                'address': 'الجزائر العاصمة'
            },
            {
                'username': 'customer2',
                'email': 'customer2@example.com',
                'full_name': 'سارة أحمد',
                'phone': '+213 555 100 002',
                'address': 'وهران'
            },
            {
                'username': 'customer3',
                'email': 'customer3@example.com',
                'full_name': 'خالد حسن',
                'phone': '+213 555 100 003',
                'address': 'قسنطينة'
            }
        ]
        
        customer_objects = []
        for cust_data in customers:
            customer = User(
                username=cust_data['username'],
                email=cust_data['email'],
                full_name=cust_data['full_name'],
                phone=cust_data['phone'],
                address=cust_data['address'],
                role='customer',
                is_active=True
            )
            customer.set_password('customer123')
            db.session.add(customer)
            customer_objects.append(customer)
        
        db.session.commit()
        
        # Create Sample Trips
        print("Creating sample trips...")
        
        # Hajj Trips
        hajj1 = Trip(
            title='برنامج الحج الاقتصادي 2026',
            description='برنامج حج شامل يتضمن الإقامة في فنادق قريبة من الحرم، وجبات، نقل مكيف، وإرشاد ديني متكامل.',
            trip_type='hajj',
            destination='مكة المكرمة - المدينة المنورة',
            price=450000,
            start_date=datetime(2026, 6, 15).date(),
            end_date=datetime(2026, 7, 5).date(),
            total_seats=50,
            available_seats=35,
            hotel_name='فندق دار الإيمان',
            hotel_rating=4,
            created_by=admin.id,
            is_active=True
        )
        db.session.add(hajj1)
        
        hajj2 = Trip(
            title='برنامج الحج الفاخر 2026',
            description='برنامج حج VIP مع إقامة 5 نجوم، غرف مطلة على الحرم، خدمة راقية ومرشدين متخصصين.',
            trip_type='hajj',
            destination='مكة المكرمة - المدينة المنورة',
            price=850000,
            start_date=datetime(2026, 6, 10).date(),
            end_date=datetime(2026, 7, 8).date(),
            total_seats=30,
            available_seats=12,
            hotel_name='فندق هيلتون مكة',
            hotel_rating=5,
            created_by=admin.id,
            is_active=True
        )
        db.session.add(hajj2)
        
        # Umrah Trips
        umrah1 = Trip(
            title='عمرة رمضان المباركة',
            description='برنامج عمرة خاص بشهر رمضان المبارك، 10 أيام شاملة الإقامة والنقل والإفطار.',
            trip_type='umrah',
            destination='مكة المكرمة - المدينة المنورة',
            price=180000,
            start_date=datetime(2026, 3, 15).date(),
            end_date=datetime(2026, 3, 25).date(),
            total_seats=40,
            available_seats=28,
            hotel_name='فندق الصفوة',
            hotel_rating=4,
            created_by=staff1.id,
            is_active=True
        )
        db.session.add(umrah1)
        
        umrah2 = Trip(
            title='عمرة نهاية الأسبوع',
            description='برنامج عمرة سريع لمدة 5 أيام، مثالي للعائلات والموظفين.',
            trip_type='umrah',
            destination='مكة المكرمة - المدينة المنورة',
            price=95000,
            start_date=datetime(2026, 4, 10).date(),
            end_date=datetime(2026, 4, 15).date(),
            total_seats=35,
            available_seats=20,
            hotel_name='فندق النور',
            hotel_rating=3,
            created_by=staff1.id,
            is_active=True
        )
        db.session.add(umrah2)
        
        # Tourism Trips
        tourism1 = Trip(
            title='جولة تركيا الساحرة',
            description='رحلة سياحية شاملة إلى تركيا: إسطنبول، كابادوكيا، أنطاليا. تشمل الإقامة، الجولات السياحية، والوجبات.',
            trip_type='tourism',
            destination='تركيا',
            price=120000,
            start_date=datetime(2026, 5, 1).date(),
            end_date=datetime(2026, 5, 10).date(),
            total_seats=45,
            available_seats=30,
            hotel_name='فندق راديسون بلو',
            hotel_rating=5,
            created_by=staff2.id,
            is_active=True
        )
        db.session.add(tourism1)
        
        tourism2 = Trip(
            title='باريس مدينة الأنوار',
            description='رحلة سياحية إلى باريس لمدة أسبوع، زيارة برج إيفل، اللوفر، ديزني لاند وأهم المعالم.',
            trip_type='tourism',
            destination='فرنسا - باريس',
            price=250000,
            start_date=datetime(2026, 6, 5).date(),
            end_date=datetime(2026, 6, 12).date(),
            total_seats=25,
            available_seats=15,
            hotel_name='فندق نوفوتيل',
            hotel_rating=4,
            created_by=staff2.id,
            is_active=True
        )
        db.session.add(tourism2)
        
        tourism3 = Trip(
            title='دبي الفاخرة',
            description='رحلة سياحية فاخرة إلى دبي: برج خليفة، نافورة دبي، سفاري صحراوي، مول الإمارات.',
            trip_type='tourism',
            destination='الإمارات - دبي',
            price=180000,
            start_date=datetime(2026, 7, 15).date(),
            end_date=datetime(2026, 7, 22).date(),
            total_seats=30,
            available_seats=18,
            hotel_name='فندق جميرا',
            hotel_rating=5,
            created_by=admin.id,
            is_active=True
        )
        db.session.add(tourism3)
        
        db.session.commit()
        
        # Create Sample Bookings
        print("Creating sample bookings...")
        
        booking1 = Booking(
            user_id=customer_objects[0].id,
            trip_id=umrah1.id,
            num_passengers=2,
            total_price=umrah1.price * 2,
            status='confirmed',
            special_requests='نريد غرفة قريبة من المصعد',
            processed_by=staff1.id,
            admin_notes='تم التأكيد والدفع'
        )
        db.session.add(booking1)
        
        booking2 = Booking(
            user_id=customer_objects[1].id,
            trip_id=tourism1.id,
            num_passengers=4,
            total_price=tourism1.price * 4,
            status='pending',
            special_requests='نحتاج غرفتين متجاورتين'
        )
        db.session.add(booking2)
        
        booking3 = Booking(
            user_id=customer_objects[2].id,
            trip_id=hajj1.id,
            num_passengers=3,
            total_price=hajj1.price * 3,
            status='confirmed',
            processed_by=admin.id,
            admin_notes='عائلة - تم الدفع كاملاً'
        )
        db.session.add(booking3)
        
        booking4 = Booking(
            user_id=customer_objects[0].id,
            trip_id=tourism2.id,
            num_passengers=2,
            total_price=tourism2.price * 2,
            status='pending',
            special_requests='هل يمكن ترتيب جولة خاصة؟'
        )
        db.session.add(booking4)
        
        db.session.commit()
        
        print("\n" + "="*50)
        print("✅ Database initialized successfully!")
        print("="*50)
        print("\n📊 Sample Data Created:")
        print(f"   - 1 Admin user")
        print(f"   - 2 Staff users")
        print(f"   - 3 Customer users")
        print(f"   - 8 Trips (2 Hajj, 2 Umrah, 4 Tourism)")
        print(f"   - 4 Sample bookings")
        print("\n🔐 Login Credentials:")
        print("   Admin:")
        print("      Email: admin@travelagency.dz")
        print("      Password: admin123")
        print("\n   Staff:")
        print("      Email: staff1@travelagency.dz")
        print("      Password: staff123")
        print("\n   Customer:")
        print("      Email: customer1@example.com")
        print("      Password: customer123")
        print("="*50)

if __name__ == '__main__':
    init_database()
