# Audio to Sketch Generator

A Flask app that transcribes an audio recording with Whisper, generates an image from the transcript with Stable Diffusion, and converts it into a pencil-style sketch.

## Requirements

- Python and FFmpeg available on the command line
- Internet access for the initial model downloads
- A CUDA GPU is optional. CPU generation may take considerably longer.

## Local setup

Create a virtual environment and install the dependencies.

```bash
python -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
```

On Windows, activate the environment with `.venv\Scripts\Activate.ps1`.

```bash
python app.py
```

Open the local address printed by Flask, choose an audio file, and submit it. The page displays the transcript and generated sketch. The app writes uploads and output to `static/uploads` and `static/outputs`.

## Project files

- `app.py` handles the web form and generation request.
- `model.py` contains transcription, image generation, and sketch conversion.
- `templates/` and `static/` contain the web interface.
