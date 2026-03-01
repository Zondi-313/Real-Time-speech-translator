import speech_recognition as sr
import pyttsx3
from googletrans import Translator  

def speak(text):
    engine = pyttsx3.init()
    engine.setProperty('rate', 150)

    engine.say(text)
    engine.runAndWait()

def speech_to_text():
    recognizer = sr.Recognizer()
    with sr.Microphone() as source:
        print("Please speak now in english...")
        recognizer.adjust_for_ambient_noise(source, duration=1)
        audio = recognizer.listen(source)

    try:
        print("Recognizing...")
        text=recognizer.recognize_google(audio)
        print(f"You said: {text}")
        return text
    except sr.UnknownValueError:
        print("Sorry, I could not understand the audio.")
    except sr.RequestError as e:
        print("API error!! {e}")
    return ""

def translate_text(text, target_language):
    translator = Translator()
    translation = translator.translate(text, dest=target_language)
    return translation.text
    print(f"Translated text: ({target_language}): {translation.text}")
    return translation.text

def display_language_options():
    print("\n---Select the translation Language---")
    print("1. French\n2. Spanish")

    choice=input("Enter your choice (1 or 2): ")
    if choice == '1':
        return 'fr'
    elif choice == '2':
        return 'es'
    else:
        print("Invalid choice. Defaulting to French.")
        return 'fr'
    
def main():
    target_language = display_language_options()
    original_text = speech_to_text()

    if original_text:
        translated_text = translate_text(original_text, target_language)
        print(f"Translated text: ({target_language}): {translated_text}")
        speak(translated_text)
        print("Translation spoken out.")
if __name__ == "__main__":
    main()