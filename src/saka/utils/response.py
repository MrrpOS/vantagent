import hassil, pyjokes, pyroasts
from datetime import datetime
from saka.integrations.home_assistant import process_ha_conversation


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
    elif (
        intent_name == "HassTurnOn"
        or intent_name == "HassTurnOff"
        or intent_name == "HassChangeColor"
    ):
        return process_ha_conversation(intent.original_text)
    elif intent_name == "RepeatAfterMe":
        repeat = slots.get("repeat")
        return (
            repeat
            if repeat is not None
            else "Please say the word you want me to repeat"
        )
    elif intent_name == "Cancel":
        return "Okay"
    else:
        return "Sorry, I couldn't understand"
