import pyttsx3  
import speech_recognition as sr
import webbrowser
import datetime
import pyjokes
import pywhatkit
import time
import os
import pyautogui
import feedparser
import re

def sptext():
    recognizer = sr.Recognizer()
    with sr.Microphone() as source:
        print("Listening...")
        recognizer.adjust_for_ambient_noise(source)
        audio = recognizer.listen(source)
        try:
            print("Recognizing...")
            data = recognizer.recognize_google(audio)
            print(data)
            return data
        except sr.UnknownValueError:
            print("Not Understand")

def speechtx(x):
    engine = pyttsx3.init()
    voices = engine.getProperty('voices')
    engine.setProperty('voice', voices[1].id)
    rate = engine.getProperty('rate')
    engine.setProperty('rate', rate-50)
    engine.say(x)
    engine.runAndWait()

def get_news():
    news = feedparser.parse("https://news.google.com/rss?hl=en-IN&gl=IN&ceid=IN:en")

    articles = news.entries

    if len(articles) == 0:
        speechtx("Sorry I could not find news")
        return

    for i in range(3):
        title = articles[i].title
        print(title)
        speechtx(title)

if __name__ == "__main__":

     wake_word = sptext()

if wake_word and "hey nikhil" in wake_word.lower():
            while True: 
                    data1 = sptext()

                    if not data1:
                        continue

                    data1 = data1.lower()

                    if "your name" in data1:
                        name= "My name is Nikhil" 
                        speechtx(name)

                    elif "old are you" in data1:
                        age= "I am 1 year old"
                        speechtx(age)

                    elif "time" in data1:
                        time = datetime.datetime.now().strftime("%I:%M %p")
                        speechtx(time)

                    elif "youtube" in data1:
                        webbrowser.open("https://www.youtube.com/")
                    
                    elif "web" in data1:
                        webbrowser.open("https://en.wikipedia.org/wiki/Virat_Kohli")

                    elif "joke" in data1:
                        joke_1 = pyjokes.get_joke(language="en", category="all")
                        print(joke_1)
                        speechtx(joke_1)

                    elif "open chrome" in data1:
                        speechtx("Opening Chrome")
                        os.startfile(r"C:\ProgramData\Microsoft\Windows\Start Menu\Programs\Google Chrome.lnk")

                    elif "open" in data1:
                        song = data1.replace("open", "")
                        pywhatkit.playonyt(song)

                    elif "exit" in data1:
                        speechtx("Thanks for using ")
                        break

                    elif "search" in data1:
                        query = data1.replace("search", "")
                        speechtx("Searching for " + query)
                        webbrowser.open("https://www.google.com/search?q=" + query)
                    
                    elif "screenshot" in data1:
                        speechtx("Taking screenshot")
                        img = pyautogui.screenshot()
                        img.save("screenshot.png")
                        os.startfile("screenshot.png")

                    elif "news" in data1:
                        speechtx("Here are the latest news")
                        get_news()  
                    

                    elif "calculate" in data1:
                        exp = data1.replace("calculate", "")
                        exp = exp.replace("plus", "+")
                        exp = exp.replace("minus", "-")
                        exp = exp.replace("into", "*")
                        exp = exp.replace("multiplied by", "*")
                        exp = exp.replace("divide", "/")
                        try:
                            result = eval(exp)
                            print(result)
                            speechtx("The answer is " + str(result))
                        except:
                            speechtx("Sorry I cannot calculate that")

                    time.sleep(10)

            else:
                print("thanks")

            
            

             
            