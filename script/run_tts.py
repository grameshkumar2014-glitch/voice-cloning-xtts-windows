from TTS.api import TTS

# Initialize the XTTS-v2 model
tts = TTS(
    model_name="tts_models/multilingual/multi-dataset/xtts_v2",
    progress_bar=True,
    gpu=False  # set True only if CUDA is installed
)

# Generate speech using your cloned voice
tts.tts_to_file(
    text="This is a demo of voice cloning using Coqui XTTS v2 on Windows.",
    speaker_wav="myvoice.wav",   # user must provide this locally
    language="en",
    file_path="output.wav"
)