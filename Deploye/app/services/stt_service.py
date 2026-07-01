# import whisper
# import json
# model = whisper.load_model('large-v2')

# result = model.transcribe(audio = 'audios/01_Introduction to HTML.mp3', language = 'hi', task='translate',word_timestamps=False)

# chunks = []
# for segment in result['segments']:
#     chunks.append({'start':segment['start'],'end':segment['end'],'text':segment['text']})
    
# print(chunks)

# with open('output.json','w') as f:
#     json.dump(chunks,f)
    

import whisper
model = whisper.load_model('large-v2')
# model = whisper.load_model("base")


def transcribe_audio(audio_path):
    """
    Convert audio to text using Whisper.
    """

    result = model.transcribe(audio = audio_path, language = 'hi', task='translate',word_timestamps=False)

    return {
        "text": result["text"],
        "segments": result.get("segments", [])
    }