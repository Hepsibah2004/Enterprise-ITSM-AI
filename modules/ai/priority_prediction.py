from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.pipeline import Pipeline


# IT incident priority training dataset

training_texts = [

    # CRITICAL PRIORITY
    "entire company network is down",
    "all employees cannot access internet",
    "critical production server is unavailable",
    "business operations completely stopped",
    "security breach affecting company systems",
    "company wide system outage",
    "payment processing system completely down",
    "critical database server has failed",
    "multiple business applications unavailable",
    "major data center outage",
    "enterprise network completely unavailable",
    "critical application outage affecting all users",
    "production environment is inaccessible",
    "serious cybersecurity incident detected",
    "company wide authentication system failure",
    "business critical infrastructure has stopped",
    "all employees unable to access corporate systems",
    "critical server failure affecting business operations",
    "major network outage across all departments",
    "production database completely unavailable",

    # HIGH PRIORITY
    "office wifi is frequently disconnecting",
    "application is crashing repeatedly",
    "multiple employees cannot access software",
    "database performance is very slow",
    "important printer is unavailable",
    "department network connectivity is unstable",
    "business application frequently stops working",
    "several employees experiencing login problems",
    "important company server responding slowly",
    "email service unavailable for one department",
    "multiple users unable to access shared files",
    "important software repeatedly producing errors",
    "VPN connection failing for several employees",
    "business reporting application is unavailable",
    "network performance affecting office productivity",
    "shared department printer is not responding",
    "database queries taking too long",
    "multiple employees experiencing application crashes",
    "important business system is malfunctioning",
    "department wide connectivity issue",

    # MEDIUM PRIORITY
    "single employee has a software issue",
    "laptop keyboard is not responding",
    "minor application error",
    "email application occasionally freezes",
    "computer mouse is malfunctioning",
    "one employee experiencing slow computer performance",
    "individual printer connection problem",
    "single user unable to open an application",
    "laptop battery is draining quickly",
    "employee experiencing occasional wifi disconnection",
    "minor software functionality problem",
    "one workstation running slowly",
    "monitor display occasionally flickers",
    "individual user experiencing email problems",
    "desktop application displaying a minor error",
    "single employee unable to access a shared folder",
    "computer audio is not working",
    "laptop webcam is malfunctioning",
    "one employee reporting application performance issues",
    "individual workstation needs troubleshooting",

    # LOW PRIORITY
    "request for software installation",
    "need access to a shared folder",
    "request for a new keyboard",
    "need help changing desktop wallpaper",
    "request for standard software update",
    "request for a new mouse",
    "need assistance installing a printer",
    "request for standard application access",
    "employee needs help configuring email signature",
    "request for routine software configuration",
    "need assistance setting up a workstation",
    "request for a monitor replacement",
    "employee requesting standard IT guidance",
    "request to install approved business software",
    "need help configuring desktop settings",
    "request for routine password assistance",
    "employee needs a standard software update",
    "request for additional workstation accessories",
    "need assistance setting up a new keyboard",
    "request for general IT support guidance"
]


training_labels = (
    ["Critical"] * 20
    + ["High"] * 20
    + ["Medium"] * 20
    + ["Low"] * 20
)


# Build machine learning pipeline

model = Pipeline([
    (
        "tfidf",
        TfidfVectorizer(
            lowercase=True,
            stop_words="english",
            ngram_range=(1, 2),
            sublinear_tf=True
        )
    ),
    (
        "classifier",
        LogisticRegression(
            max_iter=1000,
            class_weight="balanced",
            random_state=42
        )
    )
])


# Train the model

model.fit(training_texts, training_labels)


# Predict incident priority

def predict_priority(description):

    if not description or not description.strip():
        raise ValueError("Incident description cannot be empty.")

    prediction = model.predict([description])[0]

    probabilities = model.predict_proba([description])[0]

    confidence = max(probabilities) * 100

    return prediction, round(confidence, 2)
