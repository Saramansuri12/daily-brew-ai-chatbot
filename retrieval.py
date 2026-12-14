
import glob
import re

# Common words that do not help identify a topic
STOP_WORDS = {
    "how", "do", "i", "the", "a", "an", "is", "it",
    "to", "of", "for", "and", "in", "on", "my",
    "what", "where", "can", "you", "does", "after",
    "me", "your", "please", "have", "has", "be",
    "at", "with", "who", "won", "ka", "ki", "ke",
    "hai", "hain", "kya", "aur", "mein", "ek",
    "will", "when", "nobody", "helping"
}

# English, Hinglish and Hindi word matching
SYNONYMS = {
    # Storage
    "kitne": "days",
    "din": "days",
    "chalega": "last",
    "chalta": "last",
    "rahega": "last",
    "khola": "opened",
    "kholne": "opened",
    "open": "opened",
    "rakhna": "store",
    "rakhein": "store",
    "fridge": "refrigerator",

    # Brewing
    "ghar": "home",
    "kaise": "how",
    "banate": "make",
    "banana": "make",
    "banao": "make",
    "paani": "water",
    "pani": "water",
    "milayein": "mix",
    "milao": "mix",
    "chhano": "strain",

    # Orders and delivery
    "arrive": "delivery",
    "arrived": "delivery",
    "arrival": "delivery",
    "reach": "delivery",
    "reached": "delivery",
    "late": "delivery",
    "delay": "delivery",
    "delayed": "delivery",
    "status": "order",
    "parcel": "order",
    "package": "order",

    # Payments
    "paise": "payment",
    "refund": "refund",

    # Damaged products
    "toota": "damaged",
    "broken": "damaged",

    # Hindi
    "कोल्ड": "cold",
    "ब्रू": "brew",
    "खोलने": "opened",
    "खुलने": "opened",
    "बाद": "after",
    "कितने": "days",
    "दिन": "days",
    "तक": "until",
    "चलता": "last",
    "चलती": "last",
    "है": "",
    "हैं": "",
    "रखें": "store",
    "फ्रिज": "refrigerator",
    "बनाने": "make",
    "कैसे": "how",
    "twice": "duplicate",
"charged": "payment",
"charge": "payment",
"double": "duplicate",
}

IMPORTANT_WORDS = {
    "storage", "opened", "refrigerated", "days",
    "brewing", "steep", "coffee", "water",
    "caffeine", "pregnancy", "heart",
    "order", "orders", "shipping", "delivery",
    "refund", "payment", "duplicate",
    "price", "discount", "sugar",
    "damaged", "broken", "leaking", "spoiled",
    "seal", "complaint", "missing", "incorrect",
    "replacement", "quality", "arrived",
    "sugar", "added", "ingredients", "sweetened"
}


def load_kb_entries():
    entries = []

    for path in sorted(glob.glob("kb/*.txt*")):
        with open(path, encoding="utf-8") as file:
            entries.append(file.read())

    return entries


def tokenize(text):
    words = set(re.findall(r"\b[a-zA-Z0-9]+\b", text.lower()))
    return words - STOP_WORDS


def expand_question(question):
    question = question.lower()

    # Replace Hindi and Hinglish words
    for word, meaning in SYNONYMS.items():
        question = question.replace(word, meaning)

    # Replace complete English words
    for word, meaning in SYNONYMS.items():
        question = re.sub(
            r"\b" + re.escape(word) + r"\b",
            meaning,
            question
        )

    return question


def retrieve(question, top_k=1):

    entries = load_kb_entries()

    expanded_question = expand_question(question)
    question_words = tokenize(expanded_question)

    # Detect common order-related questions
    order_phrases = [
        "where is my order",
        "order has not arrived",
        "order not arrived",
        "order is late",
        "my order is late",
        "when will my order arrive",
        "when will my order reach",
        "order status",
        "delivery status",
        "where is my parcel",
        "my package is late"
    ]

    order_question = any(
        phrase in question.lower()
        for phrase in order_phrases
    )

    scored_entries = []

    for entry in entries:

        entry_words = tokenize(entry)

        # Count matching words
        matched_words = question_words & entry_words
        score = len(matched_words)

        # Give more importance to important keywords
        for word in matched_words:
            if word in IMPORTANT_WORDS:
                score += 2

        # Storage questions
        if {"opened", "last"} & question_words:
            if "storage" in entry_words:
                score += 5

        # Brewing questions
        if {"home", "make"} & question_words:
            if "brewing" in entry_words:
                score += 5

        # Damaged or missing products
        if {"damaged", "missing", "broken"} & question_words:
            if (
                "damaged" in entry.lower()
                or "returns" in entry.lower()
                or "complaint" in entry.lower()
            ):
                score += 8

        if {"duplicate", "payment", "refund"} & question_words:
            if ("duplicate" in entry.lower() or "payment" in entry.lower()):
                if "kb-011" in entry.lower():
                    score += 20
            else:
                score += 2

        # Order and delivery questions
        if order_question:
            if (
                "topic: orders" in entry.lower()
                or "kb-004" in entry.lower()
            ):
                score += 20

        # General delivery keyword matching
        if {"order", "delivery", "shipping"} & question_words:
            if (
                "topic: orders" in entry.lower()
                or "kb-004" in entry.lower()
            ):
                score += 5

        scored_entries.append((score, entry))

    # Sort highest-scoring knowledge first
    scored_entries.sort(
        key=lambda item: item[0],
        reverse=True
    )

    # Return only relevant knowledge
    selected = [
        entry
        for score, entry in scored_entries[:top_k]
        if score >= 2
    ]

    return "\n\n".join(selected)


# Test retrieval independently
if __name__ == "__main__":

    test_questions = [
        "Where is my order? It has not arrived.",
        "My order is late and I am very angry. Nobody is helping!",
        "When will my order arrive?",
        "How long does cold brew last after opening?",
        "How do I make cold brew at home?",
        "My coffee arrived damaged. What should I do?",
        "I was charged twice for my order."
    ]

    for question in test_questions:

        print("\nQuestion:", question)
        print("\nRetrieved Knowledge:")

        result = retrieve(question)

        if result:
            print(result)
        else:
            print("No relevant knowledge found.")

        print("\n" + "=" * 50)

import glob
import re

# Common words that do not help identify a topic
STOP_WORDS = {
    "how", "do", "i", "the", "a", "an", "is", "it",
    "to", "of", "for", "and", "in", "on", "my",
    "what", "where", "can", "you", "does", "after",
    "me", "your", "please", "have", "has", "be",
    "at", "with", "who", "won", "ka", "ki", "ke",
    "hai", "hain", "kya", "aur", "mein", "ek",
    "will", "when", "nobody", "helping"
}

# English, Hinglish and Hindi word matching
SYNONYMS = {
    # Storage
    "kitne": "days",
    "din": "days",
    "chalega": "last",
    "chalta": "last",
    "rahega": "last",
    "khola": "opened",
    "kholne": "opened",
    "open": "opened",
    "rakhna": "store",
    "rakhein": "store",
    "fridge": "refrigerator",

    # Brewing
    "ghar": "home",
    "kaise": "how",
    "banate": "make",
    "banana": "make",
    "banao": "make",
    "paani": "water",
    "pani": "water",
    "milayein": "mix",
    "milao": "mix",
    "chhano": "strain",

    # Orders and delivery
    "arrive": "delivery",
    "arrived": "delivery",
    "arrival": "delivery",
    "reach": "delivery",
    "reached": "delivery",
    "late": "delivery",
    "delay": "delivery",
    "delayed": "delivery",
    "status": "order",
    "parcel": "order",
    "package": "order",

    # Payments
    "paise": "payment",
    "refund": "refund",

    # Damaged products
    "toota": "damaged",
    "broken": "damaged",

    # Hindi
    "कोल्ड": "cold",
    "ब्रू": "brew",
    "खोलने": "opened",
    "खुलने": "opened",
    "बाद": "after",
    "कितने": "days",
    "दिन": "days",
    "तक": "until",
    "चलता": "last",
    "चलती": "last",
    "है": "",
    "हैं": "",
    "रखें": "store",
    "फ्रिज": "refrigerator",
    "बनाने": "make",
    "कैसे": "how"
}

IMPORTANT_WORDS = {
    "storage", "opened", "refrigerated", "days",
    "brewing", "steep", "coffee", "water",
    "caffeine", "pregnancy", "heart",
    "order", "orders", "shipping", "delivery",
    "refund", "payment", "duplicate",
    "price", "discount", "sugar",
    "damaged", "broken", "leaking", "spoiled",
    "seal", "complaint", "missing", "incorrect",
    "replacement", "quality", "arrived"
}


def load_kb_entries():
    entries = []

    for path in sorted(glob.glob("kb/*.txt*")):
        with open(path, encoding="utf-8") as file:
            entries.append(file.read())

    return entries


def tokenize(text):
    words = set(re.findall(r"\b[a-zA-Z0-9]+\b", text.lower()))
    return words - STOP_WORDS


def expand_question(question):
    question = question.lower()

    # Replace Hindi and Hinglish words
    for word, meaning in SYNONYMS.items():
        question = question.replace(word, meaning)

    # Replace complete English words
    for word, meaning in SYNONYMS.items():
        question = re.sub(
            r"\b" + re.escape(word) + r"\b",
            meaning,
            question
        )

    return question


def retrieve(question, top_k=1):

    entries = load_kb_entries()

    expanded_question = expand_question(question)
    question_words = tokenize(expanded_question)

    # Detect common order-related questions
    order_phrases = [
        "where is my order",
        "order has not arrived",
        "order not arrived",
        "order is late",
        "my order is late",
        "when will my order arrive",
        "when will my order reach",
        "order status",
        "delivery status",
        "where is my parcel",
        "my package is late"
    ]

    order_question = any(
        phrase in question.lower()
        for phrase in order_phrases
    )

    scored_entries = []

    for entry in entries:

        entry_words = tokenize(entry)

        # Count matching words
        matched_words = question_words & entry_words
        score = len(matched_words)

        # Give more importance to important keywords
        for word in matched_words:
            if word in IMPORTANT_WORDS:
                score += 2

        # Storage questions
        if {"opened", "last"} & question_words:
            if "storage" in entry_words:
                score += 5

        # Brewing questions
        if {"home", "make"} & question_words:
            if "brewing" in entry_words:
                score += 5

        # Damaged or missing products
        if {"damaged", "missing", "broken"} & question_words:
            if (
                "damaged" in entry.lower()
                or "returns" in entry.lower()
                or "complaint" in entry.lower()
            ):
                score += 8

        # Duplicate payment and refund questions
        if {"duplicate", "payment", "refund"} & question_words:
            if (
                "duplicate" in entry.lower()
                or "payment" in entry.lower()
            ):
                score += 8

        # Order and delivery questions
        if order_question:
            if (
                "topic: orders" in entry.lower()
                or "kb-004" in entry.lower()
            ):
                score += 20

        # General delivery keyword matching
        if {"order", "delivery", "shipping"} & question_words:
            if (
                "topic: orders" in entry.lower()
                or "kb-004" in entry.lower()
            ):
                score += 5

        scored_entries.append((score, entry))

    # Sort highest-scoring knowledge first
    scored_entries.sort(
        key=lambda item: item[0],
        reverse=True
    )

    # Return only relevant knowledge
    selected = [
        entry
        for score, entry in scored_entries[:top_k]
        if score >= 2
    ]

    return "\n\n".join(selected)


# Test retrieval independently
if __name__ == "__main__":

    test_questions = [
        "Where is my order? It has not arrived.",
        "My order is late and I am very angry. Nobody is helping!",
        "When will my order arrive?",
        "How long does cold brew last after opening?",
        "How do I make cold brew at home?",
        "My coffee arrived damaged. What should I do?",
        "I was charged twice for my order."
    ]

    for question in test_questions:

        print("\nQuestion:", question)
        print("\nRetrieved Knowledge:")

        result = retrieve(question)

        if result:
            print(result)
        else:
            print("No relevant knowledge found.")

        print("\n" + "=" * 50)
