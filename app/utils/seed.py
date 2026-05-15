from datetime import datetime, timedelta
import random

def seed_data():
    from app import db
    from app.models.user import User
    from app.models.complaint import Complaint

    # Create admin if not exists
    if not User.query.filter_by(username='admin').first():
        admin = User(
            username='admin',
            email='admin@police.gov.in',
            full_name='Admin Officer',
            role='admin',
            badge_number='ADM001'
        )
        admin.set_password('admin123')
        db.session.add(admin)

        officer = User(
            username='officer1',
            email='officer1@police.gov.in',
            full_name='Rajesh Kumar',
            role='officer',
            badge_number='OFF001'
        )
        officer.set_password('officer123')
        db.session.add(officer)

        viewer = User(
            username='viewer',
            email='viewer@police.gov.in',
            full_name='View Only',
            role='viewer',
            badge_number='VWR001'
        )
        viewer.set_password('viewer123')
        db.session.add(viewer)
        db.session.commit()

    # Seed sample complaints
    if Complaint.query.count() < 5:
        categories = ['Theft', 'Assault', 'Fraud', 'Cybercrime', 'Domestic Violence',
                      'Missing Person', 'Road Accident', 'Drug Offense', 'Public Nuisance', 'Vandalism']
        priorities = ['High', 'Medium', 'Low']
        statuses = ['Pending', 'Under Investigation', 'Resolved', 'Closed']
        locations = ['Maninagar', 'Navrangpura', 'Vastrapur', 'Satellite', 'Bopal',
                     'Chandkheda', 'Gota', 'Nikol', 'Bapunagar', 'Isanpur']
        complaints_data = [
            ("Rajesh Patel", "My mobile phone was stolen at CG Road market."),
            ("Priya Shah", "Domestic violence by husband, need immediate help."),
            ("Amit Verma", "Online fraud, lost Rs 50000 to fake investment scheme."),
            ("Sunita Desai", "My child went missing from school."),
            ("Vijay Mehta", "Bike stolen from parking near railway station."),
            ("Anita Joshi", "Cyberbullying on social media, threatening messages."),
            ("Ramesh Gupta", "Road accident near flyover, serious injury."),
            ("Kavita Singh", "Eve teasing and harassment near college."),
            ("Deepak Rao", "Property encroachment by neighbor."),
            ("Meena Tiwari", "Noise pollution from factory at night."),
        ]
        for i, (name, text) in enumerate(complaints_data):
            days_ago = random.randint(1, 90)
            c = Complaint(
                fir_number=f"FIR{2024000 + i + 1}",
                complainant_name=name,
                complainant_phone=f"98{random.randint(10000000, 99999999)}",
                complaint_text=text,
                category=random.choice(categories),
                predicted_category=random.choice(categories),
                confidence_score=round(random.uniform(0.6, 0.99), 2),
                priority=random.choice(priorities),
                status=random.choice(statuses),
                location=random.choice(locations),
                incident_date=datetime.utcnow() - timedelta(days=days_ago + 1),
                filed_date=datetime.utcnow() - timedelta(days=days_ago),
                officer_id=1
            )
            db.session.add(c)
        db.session.commit()
