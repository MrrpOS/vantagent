import yaml, hassil, os
from dotenv import load_dotenv
from saka.utils.intents import parse_intent
from saka.utils.response import generate_response
from saka.utils.speech import setup_voice, generate_speech
from saka.utils.rvc import convert_audio
from saka.utils.playback import playback_audio


def main():
    load_dotenv()

    with open("intents.yaml", "r", encoding="utf-8") as f:
        intents_dict = yaml.safe_load(f)

    intents = hassil.Intents.from_dict(intents_dict)

    setup_voice()

    tests = [
        # "what the current time",
        # "what is the day today",
        # "tell me a joke",
        # "roast me",
        # "turn off dry kitchen pendant light",
        # "set the color of dry kitchen pendant light to blue",
        # "cancel",
        # "what is ten plus 8",
        # "who are you",
        "should i publish my new video next week"
    ]

    for sentence in tests:
        intent = parse_intent(sentence, intents)
        response = generate_response(intent)
        print(response)
        generate_speech(response)
        # sample
        convert_audio("miku", "models/miku.pth", "models/miku.index")
        playback_audio()


if __name__ == "__main__":
    main()
