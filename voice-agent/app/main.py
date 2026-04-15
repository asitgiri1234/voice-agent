from core.stt.whisper_stt import WhisperSTT
from core.llm.intent_classifier import OllamaIntentClassifier
from services.pipeline_service import PipelineService
from core.agents.agent_controller import AgentController


# Temporary dummy tools (we'll replace later with real tools)
class DummyTool:
    def create_file(self, x):
        return {"msg": "file created", "data": x}

    def write_code(self, x):
        return {"msg": "code written", "data": x}

    def summarize(self, x):
        return {"msg": "summary", "data": x}

    def chat(self, x):
        return {"msg": "chat", "data": x}


if __name__ == "__main__":
    # Initialize STT
    stt = WhisperSTT(model_size="base")

    # Initialize LLM (Ollama)
    llm = OllamaIntentClassifier(model="llama3")

    # Initialize Agent Controller with tools
    agent = AgentController(
        file_tool=DummyTool(),
        code_tool=DummyTool(),
        text_tool=DummyTool()
    )

    # Initialize Pipeline
    pipeline = PipelineService(
        stt_service=stt,
        llm_service=llm,
        agent_controller=agent
    )

    # Test audio input
    audio_path = "input/test.wav"

    print("\n🎤 Processing audio...\n")

    result = pipeline.process_audio(audio_path)

    print("\n✅ FINAL OUTPUT:\n")
    print(result)