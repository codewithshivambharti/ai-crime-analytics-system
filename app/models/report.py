from app import db
from datetime import datetime

class Report(db.Model):
    __tablename__ = 'reports'
    id = db.Column(db.Integer, primary_key=True)
    title = db.Column(db.String(200), nullable=False)
    report_type = db.Column(db.String(50))  # daily, weekly, monthly, custom
    generated_by = db.Column(db.Integer, db.ForeignKey('users.id'))
    generated_at = db.Column(db.DateTime, default=datetime.utcnow)
    date_from = db.Column(db.DateTime)
    date_to = db.Column(db.DateTime)
    content = db.Column(db.Text)
    total_complaints = db.Column(db.Integer, default=0)
    resolved_count = db.Column(db.Integer, default=0)
    pending_count = db.Column(db.Integer, default=0)
    high_priority_count = db.Column(db.Integer, default=0)

    def __repr__(self):
        return f'<Report {self.title}>'
