class PipelineService:
    def __init__(self, stt_service, llm_service, agent_controller):
        self.stt_service = stt_service
        self.llm_service = llm_service
        self.agent_controller = agent_controller

    def process_audio(self, audio_path: str) -> dict:
        """
        Main pipeline function
        """

        # 1. Speech-to-Text
        transcription = self.stt_service.transcribe(audio_path)

        # 2. Intent Classification
        intent_data = self.llm_service.classify_intent(transcription)

        # 3. Execute Action
        result = self.agent_controller.handle_intent(intent_data)

        return {
            "transcription": transcription,
            "intent": intent_data,
            "result": result
        }