from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.pipeline import Pipeline


# Sample IT incident training data
training_texts = [
    "entire company network is down",
    "all employees cannot access internet",
    "critical production server is unavailable",
    "business operations completely stopped",
    "security breach affecting company systems",

    "office wifi is frequently disconnecting",
    "application is crashing repeatedly",
    "multiple employees cannot access software",
    "database performance is very slow",
    "important printer is unavailable",

    "single employee has a software issue",
    "laptop keyboard is not responding",
    "minor application error",
    "email application occasionally freezes",
    "computer mouse is malfunctioning",

    "request for software installation",
    "need access to a shared folder",
    "request for a new keyboard",
    "need help changing desktop wallpaper",
    "request for standard software update"
]

training_labels = (
    ["Critical"] * 5
    + ["High"] * 5
    + ["Medium"] * 5
    + ["Low"] * 5
)


model = Pipeline([
    ("tfidf", TfidfVectorizer(
        lowercase=True,
        stop_words="english",
        ngram_range=(1, 2)
    )),
    ("classifier", LogisticRegression(max_iter=1000))
])


model.fit(training_texts, training_labels)


def predict_priority(description):

    prediction = model.predict([description])[0]

    probabilities = model.predict_proba([description])[0]

    confidence = max(probabilities) * 100

    return prediction, round(confidence, 2)
