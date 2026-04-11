import whisper
from core.stt.stt_interface import STTInterface


class WhisperSTT(STTInterface):
    def __init__(self, model_size="base"):
        """
        model_size options:
        tiny, base, small, medium, large
        """
        self.model = whisper.load_model(model_size)

    def transcribe(self, audio_path: str) -> str:
        try:
            result = self.model.transcribe(audio_path)
            return result["text"]
        except Exception as e:
            return f"Error during transcription: {str(e)}"