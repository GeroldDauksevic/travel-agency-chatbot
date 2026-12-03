
import re
import json
from pathlib import Path


def load_faq():
    file_path = Path(__file__).parent / "faq.json"

    with open(file_path, "r", encoding="utf-8") as file:
        data = json.load(file)

    return data


def preprocess_text(text):
    text = text.lower()
    text = re.sub(r"[^a-z0-9\s]", " ", text)
    text = " ".join(text.split())

    return text


def detect_intent(question):
    text = preprocess_text(question)
    words = text.split()

    cancellation_words = [
        "cancel", "cancellation", "cancelled",
        "canceled", "cancelling", "canceling"
    ]

    insurance_words = [
        "insurance", "insured"
    ]

    baggage_words = [
        "baggage", "luggage", "suitcase",
        "suitcases"
    ]

    payment_words = [
        "payment", "payments", "pay", "paying"
    ]

    booking_words = [
        "book", "booking", "bookings",
        "reserve", "reservation", "reservations"
    ]

    if any(word in words for word in cancellation_words):
        return "cancellation"

    elif any(word in words for word in insurance_words):
        return "insurance"

    elif any(word in words for word in baggage_words):
        return "baggage"

    elif (
        any(word in words for word in payment_words)
        or "credit card" in text
        or "debit card" in text
        or "bank transfer" in text
    ):
        return "payment"

    elif any(word in words for word in booking_words):
        return "booking"

    else:
        return "unknown"


def get_answer(question):
    data = load_faq()
    intent = detect_intent(question)

    if intent in data["faq"]:
        return data["faq"][intent]["answer"]

    else:
        return data["fallback"]


if __name__ == "__main__":
    question = input("Enter your question: ")

    print("Processed text:", preprocess_text(question))
    print("Detected intent:", detect_intent(question))
    print("Bot:", get_answer(question))
