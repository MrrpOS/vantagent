from saka.utils.speech_to_text import listen_to_audio, transcribe


def test_listen_to_audio():
    listen_to_audio()


def test_transcribe():
    words = transcribe()
    print(words)
