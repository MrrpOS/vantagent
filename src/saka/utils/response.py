import hassil, pyjokes, pyroasts
from datetime import datetime
from saka.integrations.home_assistant import turn_on_device, turn_off_device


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
    elif intent_name == "HassTurnOn" or intent_name == "HassTurnOff":
        area = slots.get("area")
        device = slots.get("device")

        if device is None:
            return "Sorry, I couldn't find that device"

        is_turn_on = intent_name == "HassTurnOn"

        success = (
            turn_on_device(area, device)
            if is_turn_on
            else turn_off_device(area, device)
        )

        device_name = f"{area if area is not None else ''} {device}"

        return (
            f"Successfully turned {'on' if is_turn_on else 'off'} {device_name}"
            if success
            else f"Failed to turn {'on' if is_turn_on else 'off'} {device_name}"
        )
    else:
        return "Sorry, I couldn't understand"
