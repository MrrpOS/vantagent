import hassil, pyjokes, pyroasts
from datetime import datetime


def generate_response(intent: hassil.RecognizeResult | None) -> str:
    if intent is None:
        return "Sorry, I couldn't understand"

    intent_name = intent.intent.name

    if intent_name == "GetTime":
        time = datetime.now()
        return f"The time now is {time.hour} {time.minute}"
    elif intent_name == "TellJoke":
        joke = pyjokes.get_joke()
        return joke
    elif intent_name == "RoastMe":
        roast = pyroasts.get_roast()
        return roast
    else:
        return "Sorry, I couldn't understand"
