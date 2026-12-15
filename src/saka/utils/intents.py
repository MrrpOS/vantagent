import hassil
from saka.integrations.home_assistant import get_areas, get_devices


def parse_intent(
    sentence: str, intents: hassil.Intents
) -> hassil.RecognizeResult | None:
    areas = get_areas()
    devices = get_devices()

    slot_lists: dict[str, hassil.SlotList] = {
        "area": hassil.TextSlotList.from_tuples(
            [(name.lower(), name) for name in areas]
        ),
        "device": hassil.TextSlotList.from_tuples(
            [(name.lower(), name) for name in devices]
        ),
    }

    result = hassil.recognize(sentence, intents, slot_lists=slot_lists)

    if result is None:
        # print(f'{sentence}: no match')
        return None
    else:
        slots = {name: entity.value for name, entity in result.entities.items()}
        # print(f'{sentence}: intent = {result.intent.name}, slots = {slots}')
        return result
