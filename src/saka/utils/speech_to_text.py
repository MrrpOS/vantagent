import torch, threading, os
import numpy as np
import sounddevice as sd
import soundfile as sf
from faster_whisper import WhisperModel
from silero_vad import load_silero_vad, VADIterator

cpu_threads = min(4, os.cpu_count() or 2)

whisper_model = WhisperModel(
    "base", device="cpu", compute_type="int8", num_workers=1, cpu_threads=cpu_threads
)

SAMPLE_RATE = 16000
CHUNK_SIZE = 512
SILENCE_TIMEOUT = 2000
SPEECH_THRESHOLD = 0.5
MAX_RECORD_TIME = 15
MAX_CHUNKS = int((MAX_RECORD_TIME * SAMPLE_RATE) / CHUNK_SIZE)

vad_model = load_silero_vad()
vad_iterator = VADIterator(
    vad_model,
    sampling_rate=SAMPLE_RATE,
    min_silence_duration_ms=SILENCE_TIMEOUT,
    threshold=SPEECH_THRESHOLD,
)

done_talking = threading.Event()
is_speaking = False
recorded_chunks: list[np.ndarray] = []

start_time = 0
end_time = 0


def audio_callback(indata: np.ndarray, frames: int, time, status: sd.CallbackFlags):
    global is_speaking, start_time, end_time

    if done_talking.is_set():
        return

    chunk = indata[:, 0].copy()

    audio_tensor = torch.from_numpy(chunk)

    speech_dict = vad_iterator(audio_tensor, return_seconds=True)

    if speech_dict:
        if "start" in speech_dict:
            print(f"Started talking at {speech_dict['start']}s")
            is_speaking = True
            start_time = speech_dict["start"]
        elif "end" in speech_dict:
            print(f"Stopped talking at {speech_dict['end']}s")
            is_speaking = False
            done_talking.set()
            end_time = speech_dict["end"]

    if is_speaking:
        recorded_chunks.append(chunk)
        if len(recorded_chunks) >= MAX_CHUNKS:
            print(f"Max record time reached ({MAX_RECORD_TIME}s)")
            is_speaking = False
            done_talking.set()
            end_time = start_time + MAX_RECORD_TIME


def listen_to_audio():
    global done_talking, is_speaking, recorded_chunks, start_time, end_time

    done_talking = threading.Event()
    is_speaking = False
    recorded_chunks = []

    start_time = 0
    end_time = 0

    with sd.InputStream(
        samplerate=SAMPLE_RATE,
        channels=1,
        blocksize=CHUNK_SIZE,
        dtype="float32",
        callback=audio_callback,
    ):
        print("Listening...")

        while True:
            if done_talking.is_set():
                break
            sd.sleep(100)

        print(f"Speech segment: {start_time}s - {end_time}s")

        full_audio = (
            np.concatenate(recorded_chunks)
            if recorded_chunks
            else np.array([], dtype=np.float32)
        )

        if len(full_audio) > 0:
            sf.write("audio/spoken.wav", full_audio, SAMPLE_RATE, subtype="PCM_16")


def transcribe() -> str:
    segments, info = whisper_model.transcribe("audio/spoken.wav", beam_size=5)
    print(f"Language: {info.language}; Probability: {info.language_probability}")

    words: list[str] = []

    for segment in segments:
        words.append(segment.text + " ")

    return "".join(words)
