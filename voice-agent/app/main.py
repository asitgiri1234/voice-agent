from core.stt.whisper_stt import WhisperSTT
from services.pipeline_service import PipelineService
from core.agents.agent_controller import AgentController

# Temporary dummy tools (we'll build later)
class DummyTool:
    def create_file(self, x): return {"msg": "file created"}
    def write_code(self, x): return {"msg": "code written"}
    def summarize(self, x): return {"msg": "summary"}
    def chat(self, x): return {"msg": "chat"}

if __name__ == "__main__":
    stt = WhisperSTT(model_size="base")

    agent = AgentController(
        file_tool=DummyTool(),
        code_tool=DummyTool(),
        text_tool=DummyTool()
    )

    # Dummy LLM (we'll replace next step)
    class DummyLLM:
        def classify_intent(self, text):
            return {"intent": "chat", "text": text}

    pipeline = PipelineService(
        stt_service=stt,
        llm_service=DummyLLM(),
        agent_controller=agent
    )

    # Test run
    audio_path = "input/test.wav"
    result = pipeline.process_audio(audio_path)

    print(result)