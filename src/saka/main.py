import yaml, hassil
from dotenv import load_dotenv
from pathlib import Path
from saka.utils.intents import parse_intent
from saka.utils.response import generate_response
from saka.utils.speech import setup_voice, generate_speech
from saka.utils.rvc import convert_audio
from saka.utils.playback import playback_audio
from saka.utils.speech_to_text import listen_to_audio, transcribe


def main():
    load_dotenv()

    Path("audio").mkdir(parents=True, exist_ok=True)

    with open("intents.yaml", "r", encoding="utf-8") as f:
        intents_dict = yaml.safe_load(f)

    intents = hassil.Intents.from_dict(intents_dict)

    setup_voice()

    listen_to_audio()
    sentence = transcribe()
    print(sentence)

    intent = parse_intent(sentence, intents)
    response = generate_response(intent)
    print(response)

    generate_speech(response)
    convert_audio("miku", "models/miku.pth", "models/miku.index")

    playback_audio()


if __name__ == "__main__":
    main()
