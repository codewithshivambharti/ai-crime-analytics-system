import numpy as np
import joblib
import os
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.ensemble import RandomForestClassifier
from sklearn.pipeline import Pipeline
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score

MODEL_PATH = os.path.join(os.path.dirname(__file__), 'complaint_model.pkl')

# Training data: (text, category, priority)
TRAINING_DATA = [
    ("stolen mobile phone wallet purse theft robbery", "Theft", "High"),
    ("car bike vehicle stolen from parking", "Theft", "High"),
    ("house burglary break in robbery stolen jewelry", "Theft", "High"),
    ("assault battery physical attack beating violence", "Assault", "High"),
    ("domestic violence husband wife abuse beating", "Domestic Violence", "High"),
    ("sexual harassment molestation rape eve teasing", "Sexual Harassment", "High"),
    ("fraud cheating money online scam financial fraud", "Fraud", "High"),
    ("cyber crime hacking phishing online fraud social media", "Cybercrime", "Medium"),
    ("missing person child elderly woman disappeared", "Missing Person", "High"),
    ("accident road traffic collision injury vehicle", "Road Accident", "Medium"),
    ("drug selling narcotics cannabis ganja illegal substance", "Drug Offense", "High"),
    ("noise pollution loud music public nuisance disturbance", "Public Nuisance", "Low"),
    ("property damage vandalism graffiti destruction", "Vandalism", "Medium"),
    ("bribery corruption government official extortion", "Corruption", "High"),
    ("kidnapping abduction ransom hostage", "Kidnapping", "High"),
    ("murder killing homicide death suspicious", "Murder/Homicide", "High"),
    ("land property dispute encroachment illegal construction", "Property Dispute", "Medium"),
    ("eve teasing stalking harassment women street", "Harassment", "Medium"),
    ("unauthorized assembly illegal gathering protest riot", "Public Order", "Medium"),
    ("environmental pollution water air noise illegal dumping", "Environmental", "Low"),
    ("lost document id card passport driving license", "Lost Property", "Low"),
    ("fake currency counterfeit notes illegal money", "Counterfeiting", "High"),
    ("drinking alcohol public place intoxicated", "Public Disorder", "Low"),
    ("misbehavior rude behavior fight quarrel argument", "Disturbance", "Low"),
    ("gambling illegal betting game prize", "Gambling", "Medium"),
]

CATEGORIES = list(set([d[1] for d in TRAINING_DATA]))
PRIORITIES = ["High", "Medium", "Low"]

def get_priority_for_category(category):
    for _, cat, pri in TRAINING_DATA:
        if cat == category:
            return pri
    return "Medium"

def train_model():
    texts = [d[0] for d in TRAINING_DATA]
    labels = [d[1] for d in TRAINING_DATA]

    # Augment data
    augmented_texts, augmented_labels = [], []
    for text, label in zip(texts, labels):
        augmented_texts.append(text)
        augmented_labels.append(label)
        words = text.split()
        for _ in range(3):
            np.random.shuffle(words)
            augmented_texts.append(' '.join(words))
            augmented_labels.append(label)

    pipeline = Pipeline([
        ('tfidf', TfidfVectorizer(ngram_range=(1, 2), max_features=5000, stop_words='english')),
        ('clf', RandomForestClassifier(n_estimators=100, random_state=42))
    ])
    pipeline.fit(augmented_texts, augmented_labels)
    joblib.dump(pipeline, MODEL_PATH)
    return pipeline

def load_model():
    if os.path.exists(MODEL_PATH):
        return joblib.load(MODEL_PATH)
    return train_model()

def predict_complaint(text):
    model = load_model()
    prediction = model.predict([text])[0]
    proba = model.predict_proba([text])[0]
    confidence = round(float(np.max(proba)) * 100, 2)
    priority = get_priority_for_category(prediction)
    return {
        'category': prediction,
        'confidence': confidence,
        'priority': priority,
        'all_categories': list(zip(model.classes_, [round(p*100, 1) for p in proba]))
    }

# Train on first import if model doesn't exist
if not os.path.exists(MODEL_PATH):
    train_model()
