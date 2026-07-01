from app.services.stt_service import transcribe_audio

result = transcribe_audio("sample.mp3")

print(result["text"])