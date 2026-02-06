
from googletrans import Translator
import sounddevice as sd
import random
import scipy.io.wavfile as wav
import speech_recognition as sr
count = 1
while True:
    seviyeye_göre_kelimeler = {
        "kolay": ["cat", "dog", "apple", "milk", "sun","apple", "book", "cat", "dog", "house", "water", "sun", "school", "car", "friend", "tree", "milk", "bread", "happy", "blue"],
        "orta": ["banana", "school", "friend", "window", "yellow","beautiful", "teacher", "window", "garden", "family", "market", "holiday", "language", "mountain", "weather", "library", "picture", "problem", "history", "animal"],
        "zor": ["technology", "university", "information", "pronunciation", "imagination","achievement", "environment", "responsibility", "knowledge", "communication", "development", "opportunity", "experience", "independent", "technology", "government", "education", "confidence", "relationship", "improvement"]
    }

    seviye = input("Lütfen bir zorluk seviyesi girin: Seviyeler: kolay , orta , zor !")
    if seviye == "kolay":   
        kelime =   random.choice(seviyeye_göre_kelimeler["kolay"])
    if seviye == "orta":
        kelime =random.choice(seviyeye_göre_kelimeler["orta"])
    if seviye == "zor":
        kelime =    random.choice(seviyeye_göre_kelimeler["zor"])
    duration = 5  # seconds of recording
    sample_rate = 44100
    print("‼️​‼️​Dil Çevirme oyununa hoş geldin! Bu oyunun amacı karşına çıkan ingilizce kelimeleri sesli ve doğru bir şekilde türkçeye çevirmek! İşte bu kadar basit!‼️​‼️​")
    print("⚠️​Kelimeniz şu:⚠️​", kelime )
    print("Şimdi konuşun...")
    recording = sd.rec(int(duration * sample_rate), samplerate=sample_rate, channels=1, dtype="int16")
    sd.wait()
    wav.write("output.wav", sample_rate, recording)


    recognizer = sr.Recognizer()
    with sr.AudioFile("output.wav") as source:
        audio = recognizer.record(source)


        text = recognizer.recognize_google(audio, language="tr").lower()
        print("Söylediğiniz kelime:", text)
        translator = Translator()
        translated = translator.translate(text, dest="tr")
        print("Çeviriniz:", translated.text)
        if translated.text == text:
            print("Tebrikler! Doğru bildiniz!")
            count += 1
            print("Puanınız:", count)
        else:
            print("Üzgünüm! Cevap bu değil.")
            print("Doğru cevap:", translated.text)
            count -= 1
            print("Puanınız:", count)
            if count == 0 or count < 0:
                print("Puanınız sıfır oldu. Oyun bitti!")
                break

            
            