import hassil, pyjokes, pyroasts
from datetime import datetime


def generate_response(intent: hassil.RecognizeResult | None) -> str:
    if intent is None:
        return "Sorry, I couldn't understand"

    intent_name = intent.intent.name
    slots = {
        entity_name: entity.value for entity_name, entity in intent.entities.items()
    }

    if intent_name == "GetTime":
        time = datetime.now()
        return f"The time now is {time.hour} {time.minute}"
    elif intent_name == "TellJoke":
        joke = pyjokes.get_joke()
        return joke
    elif intent_name == "RoastMe":
        roast = pyroasts.get_roast()
        return roast
    elif intent_name == "HassTurnOn":
        area = slots.get("area")
        device = slots.get("device")
        return f"Sure, turning on the{area if area is not None else ''} {device}"
    else:
        return "Sorry, I couldn't understand"
