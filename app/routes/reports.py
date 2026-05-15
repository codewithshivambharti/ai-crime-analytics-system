from flask import Blueprint, render_template, redirect, url_for, flash, request
from flask_login import login_required, current_user
from app import db
from app.models.complaint import Complaint
from app.models.report import Report
from datetime import datetime, timedelta

reports = Blueprint('reports', __name__)

@reports.route('/')
@login_required
def index():
    all_reports = Report.query.order_by(Report.generated_at.desc()).all()
    return render_template('reports/index.html', reports=all_reports)

@reports.route('/generate', methods=['POST'])
@login_required
def generate():
    report_type = request.form.get('report_type', 'daily')
    now = datetime.utcnow()

    if report_type == 'daily':
        date_from = now.replace(hour=0, minute=0, second=0)
        date_to = now
        title = f"Daily Report - {now.strftime('%d %b %Y')}"
    elif report_type == 'weekly':
        date_from = now - timedelta(days=7)
        date_to = now
        title = f"Weekly Report - {(now - timedelta(days=7)).strftime('%d %b')} to {now.strftime('%d %b %Y')}"
    else:
        date_from = now.replace(day=1, hour=0, minute=0, second=0)
        date_to = now
        title = f"Monthly Report - {now.strftime('%B %Y')}"

    complaints = Complaint.query.filter(
        Complaint.filed_date >= date_from,
        Complaint.filed_date <= date_to
    ).all()

    total = len(complaints)
    resolved = sum(1 for c in complaints if c.status == 'Resolved')
    pending = sum(1 for c in complaints if c.status == 'Pending')
    high_p = sum(1 for c in complaints if c.priority == 'High')

    content = f"Total Complaints: {total}\nResolved: {resolved}\nPending: {pending}\nHigh Priority: {high_p}"

    report = Report(
        title=title,
        report_type=report_type,
        generated_by=current_user.id,
        date_from=date_from,
        date_to=date_to,
        content=content,
        total_complaints=total,
        resolved_count=resolved,
        pending_count=pending,
        high_priority_count=high_p
    )
    db.session.add(report)
    db.session.commit()
    flash(f'Report "{title}" generated successfully!', 'success')
    return redirect(url_for('reports.view', id=report.id))

@reports.route('/<int:id>')
@login_required
def view(id):
    report = Report.query.get_or_404(id)
    return render_template('reports/view.html', report=report)
