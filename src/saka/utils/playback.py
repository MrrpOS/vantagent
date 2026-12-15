import soundfile as sf
import sounddevice as sd


def playback_audio():
    data, sample_rate = sf.read("audio/out_edited.wav")
    sd.play(data, sample_rate)
    sd.wait()
