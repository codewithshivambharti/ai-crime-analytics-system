from flask import Blueprint, render_template, jsonify, request
from flask_login import login_required
from app import db
from app.models.complaint import Complaint
from sqlalchemy import func
from datetime import datetime, timedelta

analytics = Blueprint('analytics', __name__)

@analytics.route('/')
@login_required
def index():
    return render_template('analytics/index.html')

@analytics.route('/api/crime-trends')
@login_required
def crime_trends():
    days = request.args.get('days', 90, type=int)
    since = datetime.utcnow() - timedelta(days=days)
    data = db.session.query(
        Complaint.category, func.count(Complaint.id).label('count')
    ).filter(Complaint.filed_date >= since).group_by(Complaint.category).all()
    return jsonify([{'category': r[0], 'count': r[1]} for r in data])

@analytics.route('/api/monthly-trend')
@login_required
def monthly_trend():
    result = []
    for i in range(11, -1, -1):
        start = (datetime.utcnow().replace(day=1) - timedelta(days=30*i))
        end = (start + timedelta(days=31)).replace(day=1)
        count = Complaint.query.filter(
            Complaint.filed_date >= start,
            Complaint.filed_date < end
        ).count()
        result.append({'month': start.strftime('%b %Y'), 'count': count})
    return jsonify(result)

@analytics.route('/api/priority-breakdown')
@login_required
def priority_breakdown():
    data = db.session.query(
        Complaint.priority, func.count(Complaint.id)
    ).group_by(Complaint.priority).all()
    return jsonify([{'priority': r[0], 'count': r[1]} for r in data])

@analytics.route('/api/status-breakdown')
@login_required
def status_breakdown():
    data = db.session.query(
        Complaint.status, func.count(Complaint.id)
    ).group_by(Complaint.status).all()
    return jsonify([{'status': r[0], 'count': r[1]} for r in data])

@analytics.route('/api/location-heatmap')
@login_required
def location_heatmap():
    data = db.session.query(
        Complaint.location, func.count(Complaint.id)
    ).group_by(Complaint.location).order_by(func.count(Complaint.id).desc()).limit(10).all()
    return jsonify([{'location': r[0], 'count': r[1]} for r in data])
