import pyttsx3
import speech_recognition as sr
from googletrans import Translator

languages = {
    "1" : "fr",
    "2" : "es",
    "3" : "de",
    "4" : "sw",
    "5" : "it"
}

print("""
Choose a language to translate to:
1. French
2. Spanish
3. German
4. Swahili
5. Italian
""")

choice = input("Choose a language : ")
target_language = languages.get(choice)

recognizer = sr.Recognizer()

with sr.Microphone() as source:
    print("speak something in english...")
    recognizer.adjust_for_ambient_noise(source)
    audio = recognizer.listen(source)

try:
    text = recognizer.recognize_google(audio, language="en-US")
    print("You said: ", text)

    translator = Translator()
    translated = translator.translate(text, dest=target_language).text
    print("Translated : ", translated)

    engine = pyttsx3.init()
    engine.say(translated)
    engine.runAndWait()
except sr.UnknownValueError:
    print("Sorry, I could not understand the audio.")
except sr.RequestError:
    print("Could not connect to speech recognition service.")
except Exception as e:
    print("error : ", e)