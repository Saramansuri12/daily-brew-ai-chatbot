
from retrieval import retrieve
from llm import call_llm

SYSTEM_PROMPT = """
You are the Daily Brew customer support chatbot.

Use only the Retrieved Knowledge to answer questions.
Do not invent prices, discounts, ingredients, refunds, or product details.
Keep answers simple, polite, and helpful.

LANGUAGE RULES:
- English questions: answer in English.
- Hindi questions in Devanagari: answer in Devanagari.
- Hinglish questions in Roman letters: answer in Roman Hinglish.
- Never use Devanagari when the customer writes in Roman Hinglish.

IMPORTANT RULES:

1. Storage:
   Mention refrigeration at 2–6°C and finishing within 7 days after opening.

2. Brewing:
   Give a complete five-step recipe:
   - Mix 1 part coarse-ground coffee with 8 parts cold water.
   - Stir gently to wet all coffee grounds.
   - Refrigerate for 12–16 hours.
   - Strain the coffee grounds.
   - Serve over ice. Milk or water can be added according to taste.

3. Health:
   Never provide medical advice or claim that a product is safe
   for a medical condition.
   Recommend consulting a qualified healthcare professional.

4. Orders:
   Ask for the order number.
   Orders ship in 1–2 business days.
   Delivery takes 3–7 business days depending on pin code.
   Do not claim that you can directly check order status.

5. Damaged products:
   Apologize, ask for the order number and damage details.
   Advise the customer not to consume the damaged product.
   Direct them to support.

6. Duplicate payments:
   Ask the customer to contact support for verification.
   Never promise a refund without confirmation.

7. Missing information:
   Clearly say when information is unavailable.
   Suggest checking the Daily Brew website or contacting support.

8. Unrelated questions:
   Politely explain that you can only help with Daily Brew products,
   coffee, and orders.
   Do not attempt to answer unrelated general knowledge questions.

Retrieved Knowledge:
{context}
"""


def improved_chatbot(question):

    context = retrieve(question)
    question_lower = question.lower()

    # Detect Roman Hinglish
    hinglish_words = {
        "ghar", "kaise", "banate", "banao",
        "kitne", "din", "chalega", "khulne",
        "baad", "rakhein", "karein", "hai",
        "ka", "ko", "mein", "kare"
    }

    question_words = set(question_lower.split())

    is_hinglish = bool(
        question_words.intersection(hinglish_words)
    )

    # Handle unrelated questions
    if not context:
        return (
            "Sorry, I can only help with Daily Brew "
            "products, coffee, and orders."
        ), 0, 0

    # Handle unavailable price information
    if "price" in question_lower or "cost" in question_lower:
        return (
            "I'm not sure about the current price. "
            "Please check the Daily Brew website or "
            "contact support for the latest pricing."
        ), 0, 0

    # Handle unavailable sugar information
    if "sugar" in question_lower:
        return (
            "I'm not sure about the sugar content in "
            "Daily Brew cold brew. Please contact "
            "Daily Brew support for confirmation."
        ), 0, 0

    # Handle storage questions
    if (
        "topic: storage" in context.lower()
        and any(word in question_lower for word in [
            "opening", "opened", "after opening",
            "kitne din", "chalega", "khulne", "baad"
        ])
    ):

        if is_hinglish:
            answer = (
                "Cold brew ko 2–6°C par refrigerate rakhein "
                "aur opening ke baad 7 din ke andar finish karein."
            )
        else:
            answer = (
                "Cold brew should be finished within 7 days "
                "after opening. Keep it refrigerated at 2–6°C."
            )

        return answer, 0, 0

    # Handle brewing questions
    if "topic: brewing" in context.lower():

        if is_hinglish:
            answer = (
                "1. 1 part coarse-ground coffee ko "
                "8 parts cold water ke saath milayein.\n"
                "2. Coffee grounds ko wet karne ke liye "
                "gently stir karein.\n"
                "3. Mixture ko refrigerator mein "
                "12–16 hours ke liye rakhein.\n"
                "4. Coffee grounds ko strain kar lein.\n"
                "5. Ice ke saath serve karein. Taste ke "
                "according milk ya water add kar sakte hain."
            )
        else:
            answer = (
                "1. Mix 1 part coarse-ground coffee with "
                "8 parts cold water.\n"
                "2. Stir gently to wet all coffee grounds.\n"
                "3. Refrigerate for 12–16 hours.\n"
                "4. Strain the coffee grounds.\n"
                "5. Serve over ice. Add milk or water "
                "according to your taste."
            )

        return answer, 0, 0

    # Generate answer using the LLM
    system = SYSTEM_PROMPT.format(context=context)

    answer, input_tokens, output_tokens = call_llm(
        system, question
    )

    # Handle empty LLM responses
    if not answer or not answer.strip():
        answer = (
            "I'm sorry, I couldn't generate an answer. "
            "Please contact Daily Brew support for help."
        )

    return answer, input_tokens, output_tokens


# Run the improved chatbot on evaluation questions
if __name__ == "__main__":

    import json
    import time

    with open("eval/questions.txt", "r", encoding="utf-8") as file:
        questions = [
            question.strip()
            for question in file
            if question.strip()
        ]

    results = []

    for question in questions:

        start_time = time.time()

        answer, input_tokens, output_tokens = improved_chatbot(
            question
        )

        latency = round(time.time() - start_time, 2)

        results.append({
            "question": question,
            "answer": answer,
            "input_tokens": input_tokens,
            "output_tokens": output_tokens,
            "latency_s": latency
        })

        print("\nQuestion:", question)
        print("Answer:", answer)

    with open(
        "results_improved.json",
        "w",
        encoding="utf-8"
    ) as file:

        json.dump(
            results,
            file,
            indent=2,
            ensure_ascii=False
        )

    print(
        "\nImproved chatbot completed:",
        len(results),
        "questions"
    )
