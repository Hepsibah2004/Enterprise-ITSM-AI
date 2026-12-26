from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.pipeline import Pipeline


# Example IT support tickets used to train the model
training_texts = [
    # Network
    "WiFi is not connecting",
    "Internet connection is very slow",
    "Network keeps disconnecting",
    "Cannot connect to company VPN",
    "Office internet is not working",
    "Network connection failed",
    "Unable to access network drive",
    "Server connection timeout",

    # Hardware
    "Laptop screen is broken",
    "Keyboard is not working",
    "Mouse is not responding",
    "Computer is overheating",
    "Laptop battery is not charging",
    "Printer is not working",
    "Monitor display is blank",
    "Computer will not turn on",

    # Software
    "Microsoft Excel keeps crashing",
    "Application is not opening",
    "Software installation failed",
    "Windows application has an error",
    "Outlook keeps freezing",
    "Program is running very slowly",
    "Software update failed",
    "Browser keeps crashing",

    # Access Management
    "I forgot my password",
    "Account is locked",
    "Cannot log into my account",
    "Need access to company application",
    "Password reset is not working",
    "I need permission to access a folder",
    "Login credentials are not accepted",
    "Unable to access my employee account"
]

training_labels = (
    ["Network"] * 8
    + ["Hardware"] * 8
    + ["Software"] * 8
    + ["Access Management"] * 8
)


# Build the machine learning pipeline
model = Pipeline([
    ("tfidf", TfidfVectorizer(
        lowercase=True,
        stop_words="english",
        ngram_range=(1, 2)
    )),
    ("classifier", LogisticRegression(max_iter=1000))
])


# Train the model
model.fit(training_texts, training_labels)


# Recommend a support team
team_mapping = {
    "Network": "Network Support Team",
    "Hardware": "Hardware Support Team",
    "Software": "Application Support Team",
    "Access Management": "IT Access Management Team"
}


def classify_ticket(description):

    prediction = model.predict([description])[0]

    probabilities = model.predict_proba([description])[0]

    confidence = max(probabilities) * 100

    assigned_team = team_mapping[prediction]

    return prediction, confidence, assigned_team
