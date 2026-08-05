from gtts import gTTS

def text_to_speech(text):

    tts = gTTS(text)

    tts.save("response.mp3")

    return "response.mp3"