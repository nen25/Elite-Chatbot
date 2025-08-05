import spacy

nlp = spacy.load("en_core_web_sm")

def get_response(user_input):
    doc = nlp(user_input.lower())

    if "hello" in user_input.lower() or "hi" in user_input.lower():
        return "Hello! Welcome to Elite Support. How can I assist you today?"
    elif "price" in user_input.lower():
        return "Our products are affordably priced. Could you tell me which product you're interested in?"
    elif "issue" in user_input.lower() or "problem" in user_input.lower():
        return "I'm sorry to hear that. Can you describe the issue in more detail?"
    elif "thank" in user_input.lower():
        return "You're most welcome! 😊"
    else:
        return "I'm not sure how to respond to that. Can you rephrase it?"
