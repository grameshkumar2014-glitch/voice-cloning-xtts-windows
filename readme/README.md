# Voice Cloning with XTTS-v2 (Windows)

This project demonstrates an end-to-end **voice cloning pipeline**
using the open-source Coqui XTTS-v2 model on **Windows with Python 3.11**.

The repository focuses on **practical implementation**, environment setup,
and reproducible inference — not model training.

---

## Features
- Voice cloning from a short WAV sample
- Multilingual text-to-speech
- Windows-friendly Python setup
- No CLI dependency (Python API only)
- Suitable for learning, demos, and portfolio projects

---

## Requirements
- Windows 10 / 11
- Python 3.11
- PyTorch
- Coqui TTS (XTTS-v2)

---

## Installation

pip install -r requirements.txt
Usage
Place your own voice sample as:

Copy code
myvoice.wav
Run:


Copy code
python run_tts.py
Generated output:


Copy code
output.wav
Important Notes
Do NOT upload personal voice samples to GitHub

Clone only voices you own or have permission to use

This repository contains application code only

License & Model Terms
This repository’s code is released under the MIT License

The XTTS-v2 model is licensed under the Coqui Public Model License (CPML)

Credits
This project uses the open-source Coqui TTS project.