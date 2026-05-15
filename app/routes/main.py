from flask import Blueprint, render_template, jsonify
from flask_login import login_required, current_user
from app.models.complaint import Complaint
from app.models.user import User
from app import db
from sqlalchemy import func
from datetime import datetime, timedelta

main = Blueprint('main', __name__)

@main.route('/')
@main.route('/dashboard')
@login_required
def dashboard():
    total = Complaint.query.count()
    pending = Complaint.query.filter_by(status='Pending').count()
    resolved = Complaint.query.filter_by(status='Resolved').count()
    high_priority = Complaint.query.filter_by(priority='High').count()
    recent = Complaint.query.order_by(Complaint.filed_date.desc()).limit(8).all()

    # Fix: convert Row objects to plain list of lists
    cat_rows = db.session.query(Complaint.category, func.count(Complaint.id))\
        .group_by(Complaint.category).all()
    cat_data = [[row[0] or 'Unknown', row[1]] for row in cat_rows]

    # Monthly trend (last 6 months)
    monthly = []
    for i in range(5, -1, -1):
        month_start = (datetime.utcnow().replace(day=1) - timedelta(days=30*i))
        month_end = (month_start + timedelta(days=31)).replace(day=1)
        count = Complaint.query.filter(
            Complaint.filed_date >= month_start,
            Complaint.filed_date < month_end
        ).count()
        monthly.append({'month': month_start.strftime('%b %Y'), 'count': count})

    return render_template('dashboard.html',
        total=total, pending=pending, resolved=resolved,
        high_priority=high_priority, recent=recent,
        cat_data=cat_data, monthly=monthly)

@main.route('/api/stats')
@login_required
def api_stats():
    cat_data = db.session.query(Complaint.category, func.count(Complaint.id))\
        .group_by(Complaint.category).all()
    priority_data = db.session.query(Complaint.priority, func.count(Complaint.id))\
        .group_by(Complaint.priority).all()
    status_data = db.session.query(Complaint.status, func.count(Complaint.id))\
        .group_by(Complaint.status).all()
    return jsonify({
        'categories': [{'name': k, 'count': v} for k, v in cat_data],
        'priorities': [{'name': k, 'count': v} for k, v in priority_data],
        'statuses': [{'name': k, 'count': v} for k, v in status_data],
    })