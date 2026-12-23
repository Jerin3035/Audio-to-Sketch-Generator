import os
import cv2
import whisper
import torch
import numpy as np
from PIL import Image
from diffusers import StableDiffusionPipeline


class AudioToSketchGenerator:

    def __init__(self):

        self.device = "cuda" if torch.cuda.is_available() else "cpu"

        print("Loading Whisper Model...")
        self.whisper_model = whisper.load_model("base")

        print("Loading Stable Diffusion...")

        self.pipe = StableDiffusionPipeline.from_pretrained(
            "runwayml/stable-diffusion-v1-5",
            torch_dtype=torch.float16 if self.device == "cuda" else torch.float32
        )

        self.pipe = self.pipe.to(self.device)

        print("Models Loaded Successfully!")

    def speech_to_text(self, audio_path):

        result = self.whisper_model.transcribe(audio_path)

        return result["text"]

    def image_to_sketch(self, image):

        img = np.array(image)

        gray = cv2.cvtColor(img, cv2.COLOR_RGB2GRAY)

        inverted = 255 - gray

        blur = cv2.GaussianBlur(inverted, (21, 21), 0)

        inverted_blur = 255 - blur

        sketch = cv2.divide(gray, inverted_blur, scale=256)

        return Image.fromarray(sketch)

    def generate(self, audio_path, output_path):

        prompt = self.speech_to_text(audio_path)

        print("Recognized Text :", prompt)

        image = self.pipe(
            prompt=prompt,
            guidance_scale=7.5,
            num_inference_steps=30
        ).images[0]

        sketch = self.image_to_sketch(image)

        os.makedirs(os.path.dirname(output_path), exist_ok=True)

        sketch.save(output_path)

        return {
            "text": prompt,
            "image": output_path
        }


generator = AudioToSketchGenerator()
