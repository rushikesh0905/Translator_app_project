import speech_recognition as sr
from deep_translator import GoogleTranslator
from gtts import gTTS
import os
import platform
import time
import subprocess

# Supported languages (ISO codes)
LANGUAGES = {
    "en": "english",
    "es": "spanish",
    "fr": "french",
    "de": "german",
    "it": "italian",
    "pt": "portuguese",
    "ru": "russian",
    "hi": "hindi",
    "zh-cn": "chinese (simplified)",
    "ja": "japanese",
    "ko": "korean",
    "ar": "arabic",
    "tr": "turkish",
    "bn": "bengali",
    "ta": "tamil",
    "te": "telugu",
    "ur": "urdu",
}

# Function to list available languages
def list_languages():
    print("\nAvailable languages:")
    for code, name in LANGUAGES.items():
        print(f"{code}: {name}")
    print("\n")

# Function to convert speech to text
def speech_to_text(recognizer, microphone, source_language):
    with microphone as source:
        print(f"\n🎙 Please speak in {LANGUAGES.get(source_language, 'the source language')}...")
        recognizer.adjust_for_ambient_noise(source)  # Adjust for background noise
        audio = recognizer.listen(source)
        try:
            text = recognizer.recognize_google(audio, language=source_language)
            print(f"\n🔹 Original Text: {text}")
            return text
        except sr.UnknownValueError:
            print("\n⚠ Sorry, I could not understand the audio. Try again.")
            return None
        except sr.RequestError:
            print("\n⚠ Network error. Please check your internet connection.")
            return None

# Function to convert text to speech
def text_to_speech(text, language):
    try:
        tts = gTTS(text=text, lang=language)
        audio_file = "translated_audio.mp3"

        # Remove existing file if exists
        if os.path.exists(audio_file):
            os.remove(audio_file)

        tts.save(audio_file)

        # Ensure the file is created before playing
        time.sleep(1)

        # Play the audio file based on OS
        if platform.system() == "Windows":
            os.system(f"start {audio_file}")  # Works for Windows
        elif platform.system() == "Darwin":  # macOS
            os.system(f"afplay {audio_file}")
        else:  # Linux
            subprocess.call(["mpg321", audio_file])

    except Exception as e:
        print(f"\n⚠ Error in text-to-speech: {e}")

# Function to translate text
def translate_text(text, target_language):
    try:
        translated = GoogleTranslator(source='auto', target=target_language).translate(text)
        print(f"\n🔹 Translated Text: {translated}")
        return translated
    except Exception as e:
        print(f"\n⚠ Translation error: {e}")
        return None

# Function to handle text-to-text translation
def text_to_text(target_language):
    text = input("\nEnter text for translation: ").strip()
    if text:
        translated_text = translate_text(text, target_language)
        if translated_text:
            text_to_speech(translated_text, target_language)
    else:
        print("\n⚠ No text entered. Try again.")

# Main execution
if __name__ == "__main__":
    recognizer = sr.Recognizer()
    microphone = sr.Microphone()

    # Display available languages
    list_languages()

    # Ask user for source and target languages
    source_language = input("\nEnter the source language code (e.g., 'en' for English): ").strip()
    target_language = input("Enter the target language code (e.g., 'es' for Spanish): ").strip()

    # Validate language codes
    if source_language not in LANGUAGES or target_language not in LANGUAGES:
        print("\n⚠ Invalid language code. Please refer to the list of available languages.")
    else:
        while True:  # Infinite loop for multiple translations
            print("\nChoose the translation method:")
            print("1️⃣ Text-to-Text (Translate text input)")
            print("2️⃣ Speech-to-Text (Translate speech input into text)")
            print("3️⃣ Speech-to-Speech (Translate speech input into speech)")
            print("4️⃣ Exit")

            mode = input("\nEnter 1, 2, 3, or 4 to choose an option: ").strip()

            if mode == "1":  # Text-to-Text
                text_to_text(target_language)

            elif mode == "2":  # Speech-to-Text
                text = speech_to_text(recognizer, microphone, source_language)
                if text:
                    translate_text(text, target_language)

            elif mode == "3":  # Speech-to-Speech
                text = speech_to_text(recognizer, microphone, source_language)
                if text:
                    translated_text = translate_text(text, target_language)
                    if translated_text:
                        text_to_speech(translated_text, target_language)

            elif mode == "4":  # Exit program
                print("\n👋 Exiting the translator. Goodbye!")
                break

            else:
                print("\n⚠ Invalid choice. Please enter 1, 2, 3, or 4.")
