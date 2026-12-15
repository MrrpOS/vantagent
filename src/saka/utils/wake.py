import pyaudio
import numpy as np
from openwakeword.utils import download_models
from openwakeword.model import Model


def listen_wakeword():
    download_models()

    model = Model(wakeword_models=["hey_stron_tium"])

    CHUNK = 1280
    audio = pyaudio.PyAudio()
    stream = audio.open(
        format=pyaudio.paInt16,
        channels=1,
        rate=16000,
        input=True,
        frames_per_buffer=CHUNK,
    )

    try:
        while True:
            raw = stream.read(CHUNK, exception_on_overflow=True)
            audio_data = np.frombuffer(raw, dtype=np.int16)

            prediction = model.predict(audio_data)
            if prediction["hey_stron_tium"] > 0.5:  # type: ignore
                print("Waked")
    except Exception as e:
        print(e)
    finally:
        stream.stop_stream()
        stream.close()
        audio.terminate()
