import speech_recognition as sr
from translate import Translator
from gtts import gTTS
import os
import time
import pyglet
import playsound
import requests
import subprocess
from tempfile import TemporaryFile
def hear():
    r = sr.Recognizer()  # initialize recognizer
    with sr.Microphone() as source:  # mention source it will be  either Microphone or audio files.
        #print("Speak Anything :")
        audio = r.listen(source)  # listen to the source
        try:
            text = r.recognize_google(audio,language="kn-IN")  # use recognizer to convert  our audio into text part.
            #print("You said : {}".format(text))
            # translate=Translator(from_lang='kn',to_lang='en')
            # text=translate.translate(text)
        except:
            text="Sorry could not recognize your voice"
    return text

def speak(text):
    # translate1= Translator(to_lang='kn')
    # text = translate1.translate(text)
    tts = gTTS(text=text, lang='kn')
    testfile = "temp.mp3"
    tts.save(testfile)
    filename = 'temp.mp3'
    tts.save(filename)

    music = pyglet.media.load(filename, streaming=False)
    music.play()

    time.sleep(music.duration)
   # music.delete()
    # prevent from killing
    os.remove(filename)  # remove temperory file
    # os.system("mpg123 /tmp/temp.mp3")
    # os.system("clear")
    # os.system("rm %s" % (testfile))

#sender=input("what is your name\n")
speak("Welcome")
botmsg=""
while botmsg!="Bye":
    message = hear()
    while message=="Sorry could not recognize your voice":
        message = hear()
    print(message)
    print("sending message now...")
    r=requests.post('http://localhost:5002/webhooks/rest/webhook',json={"message":message})
    # #print("bot says, ",end=' ')
    for i in r.json():
    #     #print(i)
         botmsg=i['text']
         print(botmsg)
    #     #print(f"{i['text']}")
         speak(botmsg)
# run this in terminal-rasa run -m models --endpoints endpoints.yml --port 5002 --credentials credentials.yml
# rasa run -m models --enable-api --cors "*" --debug


