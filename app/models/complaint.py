from app import db
from datetime import datetime

class Complaint(db.Model):
    __tablename__ = 'complaints'
    id = db.Column(db.Integer, primary_key=True)
    fir_number = db.Column(db.String(20), unique=True, nullable=False)
    complainant_name = db.Column(db.String(150), nullable=False)
    complainant_phone = db.Column(db.String(15))
    complainant_address = db.Column(db.Text)
    complaint_text = db.Column(db.Text, nullable=False)
    category = db.Column(db.String(50))          # AI predicted
    predicted_category = db.Column(db.String(50))
    confidence_score = db.Column(db.Float, default=0.0)
    priority = db.Column(db.String(10), default='Medium')  # High, Medium, Low
    status = db.Column(db.String(20), default='Pending')   # Pending, Under Investigation, Resolved, Closed
    location = db.Column(db.String(200))
    incident_date = db.Column(db.DateTime)
    filed_date = db.Column(db.DateTime, default=datetime.utcnow)
    resolved_date = db.Column(db.DateTime)
    officer_id = db.Column(db.Integer, db.ForeignKey('users.id'))
    notes = db.Column(db.Text)
    updated_at = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)

    def __repr__(self):
        return f'<Complaint {self.fir_number}>'

    def to_dict(self):
        return {
            'id': self.id,
            'fir_number': self.fir_number,
            'complainant_name': self.complainant_name,
            'complaint_text': self.complaint_text,
            'category': self.category,
            'priority': self.priority,
            'status': self.status,
            'location': self.location,
            'filed_date': self.filed_date.strftime('%Y-%m-%d') if self.filed_date else '',
        }
