import json
import os

from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression


class VitaNLU:
    def __init__(self, intents_path="data/intents.json"):
        self.intents_path = intents_path
        self.vectorizer = TfidfVectorizer()
        self.classifier = LogisticRegression(max_iter=1000)
        self.tags = []
        self.fallback_tag = "fallback"
        self._load_and_train()

    def _load_and_train(self):
        if not os.path.exists(self.intents_path):
            raise FileNotFoundError(f"Intents file not found at {self.intents_path}")

        with open(self.intents_path, "r", encoding="utf-8") as f:
            data = json.load(f)

        texts = []
        labels = []

        for intent in data["intents"]:
            tag = intent["tag"]
            if tag == self.fallback_tag:
                continue  # no patterns for fallback
            for p in intent["patterns"]:
                texts.append(p)
                labels.append(tag)

        if not texts:
            raise ValueError("No training data found in intents.json")

        X = self.vectorizer.fit_transform(texts)
        self.classifier.fit(X, labels)
        self.tags = sorted(list(set(labels)))

        self.intents_data = data["intents"]

    def predict_intent(self, text, threshold=0.15):  # lowered threshold

        """
        Returns (tag, confidence)
        If confidence is below threshold, returns fallback.
        """
        X = self.vectorizer.transform([text])
        probs = self.classifier.predict_proba(X)[0]
        max_idx = probs.argmax()
        confidence = probs[max_idx]
        tag = self.classifier.classes_[max_idx]

        if confidence < threshold:
            return self.fallback_tag, confidence
        return tag, confidence

    def get_responses_for_tag(self, tag):
        for intent in self.intents_data:
            if intent["tag"] == tag:
                return intent["responses"]
        # fallback if tag not found
        for intent in self.intents_data:
            if intent["tag"] == self.fallback_tag:
                return intent["responses"]
        return ["I'm not sure how to respond to that."]
