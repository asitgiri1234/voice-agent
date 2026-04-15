import requests
import json
from core.llm.llm_interface import LLMInterface


class OllamaIntentClassifier(LLMInterface):
    def __init__(self, model="llama3"):
        self.model = model
        self.url = "http://localhost:11434/api/generate"

    def classify_intent(self, text: str) -> dict:
        prompt = f"""
You are an AI assistant that extracts structured intent.

Supported intents:
- create_file
- write_code
- summarize
- chat

Return ONLY valid JSON.

User input:
{text}

Example output:
{{
  "intent": "write_code",
  "filename": "retry.py",
  "language": "python",
  "content": "retry logic function"
}}
"""

        try:
            response = requests.post(self.url, json={
                "model": self.model,
                "prompt": prompt,
                "stream": False
            })

            data = response.json()

            # 🔍 Debug output (VERY IMPORTANT)
            print("\n🔍 Ollama raw response:\n", data)

            raw_output = data.get("response")

            if not raw_output:
                return {
                    "intent": "chat",
                    "text": text,
                    "error": data
                }

            return json.loads(raw_output)

        except Exception as e:
            return {
                "intent": "chat",
                "text": text,
                "error": str(e)
            }