from abc import ABC, abstractmethod


class STTInterface(ABC):
    @abstractmethod
    def transcribe(self, audio_path: str) -> str:
        pass