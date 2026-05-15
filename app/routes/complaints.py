from flask import Blueprint, render_template, redirect, url_for, flash, request, jsonify
from flask_login import login_required, current_user
from app import db
from app.models.complaint import Complaint
from app.ml.classifier import predict_complaint
from datetime import datetime
import random, string

complaints = Blueprint('complaints', __name__)

def generate_fir():
    year = datetime.utcnow().year
    rand = ''.join(random.choices(string.digits, k=6))
    return f"FIR{year}{rand}"

@complaints.route('/')
@login_required
def index():
    page = request.args.get('page', 1, type=int)
    search = request.args.get('search', '')
    category = request.args.get('category', '')
    status = request.args.get('status', '')
    priority = request.args.get('priority', '')

    query = Complaint.query
    if search:
        query = query.filter(
            Complaint.complainant_name.ilike(f'%{search}%') |
            Complaint.fir_number.ilike(f'%{search}%') |
            Complaint.complaint_text.ilike(f'%{search}%')
        )
    if category:
        query = query.filter_by(category=category)
    if status:
        query = query.filter_by(status=status)
    if priority:
        query = query.filter_by(priority=priority)

    complaints_list = query.order_by(Complaint.filed_date.desc()).paginate(page=page, per_page=10)
    categories = db.session.query(Complaint.category).distinct().all()
    return render_template('complaints/index.html',
        complaints=complaints_list, categories=[c[0] for c in categories],
        search=search, filter_category=category, filter_status=status, filter_priority=priority)

@complaints.route('/new', methods=['GET', 'POST'])
@login_required
def new():
    if request.method == 'POST':
        text = request.form.get('complaint_text', '')
        prediction = predict_complaint(text)
        complaint = Complaint(
            fir_number=generate_fir(),
            complainant_name=request.form.get('complainant_name'),
            complainant_phone=request.form.get('complainant_phone'),
            complainant_address=request.form.get('complainant_address'),
            complaint_text=text,
            category=prediction['category'],
            predicted_category=prediction['category'],
            confidence_score=prediction['confidence'],
            priority=prediction['priority'],
            location=request.form.get('location'),
            incident_date=datetime.strptime(request.form.get('incident_date'), '%Y-%m-%d') if request.form.get('incident_date') else None,
            officer_id=current_user.id,
            status='Pending'
        )
        db.session.add(complaint)
        db.session.commit()
        flash(f'Complaint filed! FIR Number: {complaint.fir_number}. AI Category: {prediction["category"]} ({prediction["confidence"]}% confidence)', 'success')
        return redirect(url_for('complaints.view', id=complaint.id))
    return render_template('complaints/new.html')

@complaints.route('/<int:id>')
@login_required
def view(id):
    complaint = Complaint.query.get_or_404(id)
    return render_template('complaints/view.html', complaint=complaint)

@complaints.route('/<int:id>/edit', methods=['GET', 'POST'])
@login_required
def edit(id):
    complaint = Complaint.query.get_or_404(id)
    if request.method == 'POST':
        complaint.status = request.form.get('status')
        complaint.priority = request.form.get('priority')
        complaint.category = request.form.get('category')
        complaint.notes = request.form.get('notes')
        if complaint.status == 'Resolved' and not complaint.resolved_date:
            complaint.resolved_date = datetime.utcnow()
        db.session.commit()
        flash('Complaint updated successfully!', 'success')
        return redirect(url_for('complaints.view', id=id))
    return render_template('complaints/edit.html', complaint=complaint)

@complaints.route('/predict', methods=['POST'])
@login_required
def predict():
    text = request.json.get('text', '')
    if not text:
        return jsonify({'error': 'No text provided'}), 400
    result = predict_complaint(text)
    return jsonify(result)
