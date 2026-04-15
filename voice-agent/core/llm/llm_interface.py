from abc import ABC, abstractmethod


class LLMInterface(ABC):
    @abstractmethod
    def classify_intent(self, text: str) -> dict:
        pass