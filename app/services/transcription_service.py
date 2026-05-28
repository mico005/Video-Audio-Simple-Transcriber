import whisper
import torch


class TranscriptionService:
    def __init__(self):
        self.device = "cuda" if torch.cuda.is_available() else "cpu"
        self.model = whisper.load_model("turbo", device=self.device)

    def transcribe(self, filepath: str) -> dict:
        return self.model.transcribe(filepath)
