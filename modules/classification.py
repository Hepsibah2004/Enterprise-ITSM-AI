from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.pipeline import Pipeline


# IT incident training dataset

training_texts = [

    # NETWORK INCIDENTS
    "WiFi is not connecting",
    "Internet connection is very slow",
    "Network keeps disconnecting",
    "Cannot connect to company VPN",
    "Office internet is not working",
    "Network connection failed",
    "Unable to access network drive",
    "Server connection timeout",
    "Corporate network is unavailable",
    "Employees cannot access internet",
    "Router is not responding",
    "DNS resolution failed",
    "VPN connection keeps dropping",
    "Unable to connect to office network",
    "Network latency is extremely high",
    "Cannot access internal company server",
    "Wireless network authentication failed",
    "Internet connectivity issue across office",
    "Network cable connection problem",
    "Company intranet is unavailable",

    # HARDWARE INCIDENTS
    "Laptop screen is broken",
    "Keyboard is not working",
    "Mouse is not responding",
    "Computer is overheating",
    "Laptop battery is not charging",
    "Printer is not working",
    "Monitor display is blank",
    "Computer will not turn on",
    "Laptop makes unusual noise",
    "Desktop computer keeps restarting",
    "USB port is not working",
    "Laptop screen is flickering",
    "Printer paper is getting stuck",
    "Computer fan is making noise",
    "External monitor is not detected",
    "Laptop charging port is damaged",
    "Keyboard keys are malfunctioning",
    "Hard drive is not detected",
    "Webcam hardware is not responding",
    "Computer power supply failure",

    # SOFTWARE INCIDENTS
    "Microsoft Excel keeps crashing",
    "Application is not opening",
    "Software installation failed",
    "Windows application has an error",
    "Outlook keeps freezing",
    "Program is running very slowly",
    "Software update failed",
    "Browser keeps crashing",
    "Application displays unexpected errors",
    "Unable to install company software",
    "Microsoft Word is not responding",
    "Desktop application crashes frequently",
    "Software compatibility problem",
    "Application update is unsuccessful",
    "Email application is freezing",
    "Program installation is incomplete",
    "Database application is not responding",
    "Browser displays a loading error",
    "Application performance is very slow",
    "Software license activation failed",

    # ACCESS MANAGEMENT INCIDENTS
    "I forgot my password",
    "Account is locked",
    "Cannot log into my account",
    "Need access to company application",
    "Password reset is not working",
    "I need permission to access a folder",
    "Login credentials are not accepted",
    "Unable to access my employee account",
    "Employee account authentication failed",
    "Request access to shared company files",
    "My corporate account is disabled",
    "Unable to sign in to company portal",
    "Need administrator access",
    "Multi factor authentication is failing",
    "User account permission denied",
    "Forgot corporate login credentials",
    "Access request for business application",
    "Cannot authenticate using employee account",
    "Permission denied when opening shared folder",
    "Request password reset for company account"
]


training_labels = (
    ["Network"] * 20
    + ["Hardware"] * 20
    + ["Software"] * 20
    + ["Access Management"] * 20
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


# Train model

model.fit(training_texts, training_labels)


# Support team mapping

team_mapping = {
    "Network": "Network Support Team",
    "Hardware": "Hardware Support Team",
    "Software": "Application Support Team",
    "Access Management": "IT Access Management Team"
}


# Classify incoming IT support ticket

def classify_ticket(description):

    if not description or not description.strip():
        raise ValueError("Ticket description cannot be empty.")

    prediction = model.predict([description])[0]

    probabilities = model.predict_proba([description])[0]

    confidence = max(probabilities) * 100

    assigned_team = team_mapping[prediction]

    return prediction, round(confidence, 2), assigned_team
