import json

from config import Config


def load_faqs():
    with open(Config.FAQ_DATA_PATH, "r", encoding="utf-8") as f:
        data = json.load(f)
    return data["faqs"]


FAQS = load_faqs()

DEFAULT_RESPONSE = {
    "en": "I'm sorry, I don't have that information yet. Please contact the front desk for assistance.",
    "es": "Lo siento, todavía no tengo esa información. Por favor contacta a la recepción para más ayuda.",
}


def find_best_match(user_message):
    message_lower = user_message.lower()
    best_faq = None
    best_score = 0

    for faq in FAQS:
        score = 0
        for keyword in faq["keywords"]:
            if keyword.lower() in message_lower:
                score += 1
        if score > best_score:
            best_score = score
            best_faq = faq

    return best_faq


def get_response(user_message, language="en"):
    if not user_message or not user_message.strip():
        return DEFAULT_RESPONSE.get(language, DEFAULT_RESPONSE["en"])

    matched_faq = find_best_match(user_message)

    if matched_faq is None:
        return DEFAULT_RESPONSE.get(language, DEFAULT_RESPONSE["en"])

    return matched_faq["answer"].get(language, matched_faq["answer"]["en"])
