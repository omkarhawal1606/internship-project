import sys
import threading
import time
import openai
from openai import OpenAI
import google.generativeai as genai
import speech_recognition as sr
import webbrowser
import pyttsx3
import requests
import pyautogui
import os
import pygame
from gtts import gTTS
from PyQt6.QtWidgets import QApplication, QWidget, QVBoxLayout, QLabel, QPushButton, QTextEdit, QHBoxLayout, QFrame, QStackedWidget
from PyQt6.QtGui import QFont, QPixmap, QMovie, QColor, QPalette
from PyQt6.QtCore import Qt

import musicLibrary

# Initialize Text-to-Speech Engine
engine = pyttsx3.init()
engine.setProperty("rate", 150)

newsapi = "ffaa0a8e88b5448c81fcce0c6a2a8ba3"

class HoloJarvisUI(QWidget):
  def __init__(self):
       super().__init__()
       self.initUI()

  def aiProcess(self, command):
        client = OpenAI(api_key="#apikey"
        )

        completion = client.chat.completions.create(
        model="gpt-3.5-turbo",
        messages=[
        {"role": "system", "content": "You are a virtual assistant named jarvis skilled in general tasks like Alexa and Google Cloud. Give short responses please"},
        {"role": "user", "content": command}
    ]
    )

        return completion.choices[0].message.content
        
  def initUI(self):
        self.setWindowTitle("J.A.R.V.I.S - AI Assistant")
        self.setGeometry(100, 100, 900, 700)
        self.setStyleSheet("background-color: #0A0A0A; border-radius: 20px;")

        layout = QHBoxLayout()

        # Sidebar
        self.sidebar = QFrame(self)
        self.sidebar.setFixedWidth(200)
        self.sidebar.setStyleSheet("background-color: #1A1A1A; border-radius: 10px;")
        layout.addWidget(self.sidebar)

        sidebar_layout = QVBoxLayout()
        self.sidebar.setLayout(sidebar_layout)

        # Sidebar Buttons
        self.activate_button = QPushButton("🛸 Activate Jarvis", self)
        self.activate_button.setFont(QFont("Arial", 14, QFont.Weight.Bold))
        self.activate_button.setStyleSheet(self.button_style("#0077CC"))
        self.activate_button.clicked.connect(self.start_listening)
        sidebar_layout.addWidget(self.activate_button)
        

        self.shutdown_button = QPushButton("🔴 Shutdown", self)
        self.shutdown_button.setFont(QFont("Arial", 14, QFont.Weight.Bold))
        self.shutdown_button.setStyleSheet(self.button_style("#D32F2F"))
        self.shutdown_button.clicked.connect(self.stop_listening)
        sidebar_layout.addWidget(self.shutdown_button)
    
        # Main Content Area
        self.content_area = QStackedWidget(self)
        layout.addWidget(self.content_area)

        # Main Page
        self.main_page = QWidget()
        self.main_layout = QVBoxLayout()

        # Sci-Fi Animated Jarvis GIF
        self.gif_label = QLabel(self)
        self.movie = QMovie("JJJ.gif")  # Add a high-tech animated hologram gif
        self.gif_label.setMovie(self.movie)
        self.movie.start()
        self.gif_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.main_layout.addWidget(self.gif_label)

        # Title Label
        self.title_label = QLabel("J.A.R.V.I.S", self)
        self.title_label.setFont(QFont("Arial", 22, QFont.Weight.Bold))
        self.title_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.title_label.setStyleSheet("color: #00FFCC;")
        self.main_layout.addWidget(self.title_label)

        # Status Label
        self.status_label = QLabel("🔵 Ready for Activation...", self)
        self.status_label.setFont(QFont("Arial", 14))
        self.status_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.status_label.setStyleSheet("color: #AAAAAA;")
        self.main_layout.addWidget(self.status_label)

        # Command Log
        self.command_log = QTextEdit(self)
        self.command_log.setFont(QFont("Arial", 12))
        self.command_log.setReadOnly(True)
        self.command_log.setStyleSheet("""
            background-color: #1A1A1A; border: 1px solid #333; color: white;
            padding: 10px; border-radius: 10px;
        """)
        self.main_layout.addWidget(self.command_log)

        self.main_page.setLayout(self.main_layout)
        self.content_area.addWidget(self.main_page)

        layout.setStretch(0, 1)
        layout.setStretch(1, 5)
        self.setLayout(layout)


  def speak(self, text):
        tts = gTTS(text)
        tts.save('temp.mp3')

        # Initialize Pygame mixer
        pygame.mixer.init()

        # Load the MP3 file
        pygame.mixer.music.load('temp.mp3')

        # Play the MP3 file
        pygame.mixer.music.play()

        # Keep the program running until the music stops playing
        while pygame.mixer.music.get_busy():
            pygame.time.Clock().tick(10)

        pygame.mixer.music.unload()
        os.remove("temp.mp3")

  def button_style(self, color):
        return f"""
            QPushButton {{
                background-color: {color}; color: white; padding: 15px;
                border-radius: 10px; margin: 10px;
            }}
            QPushButton:hover {{
                background-color: {self.darken_color(color)};
            }}
        """

  def darken_color(self, color):
        # Simple function to darken the color for hover effect
        r, g, b = [int(color[i:i+2], 16) for i in (1, 3, 5)]
        return f"#{max(0, r - 30):02x}{max(0, g - 30):02x}{max(0, b - 30):02x}"


  def processCommand(self, c):
        #command = command.lower()

        if "open google" in c.lower():
            webbrowser.open("https://google.com")
            self.speak("opening google")
        elif "open facebook" in c.lower():
            webbrowser.open("https://facebook.com")
        elif "open youtube" in c.lower():
            webbrowser.open("https://youtube.com")
            self.speak("opening youtube")
        elif "open linkedin" in c.lower():
            webbrowser.open("https://linkedin.com")
            self.speak("opening linkedin")
        elif "open whatsapp" in c.lower():
            webbrowser.open("https://www.whatsapp.com/")
            self.speak("opening whatsapp")
        elif "open instagram" in c.lower():
            webbrowser.open("https://www.instagram.com/")
            self.speak("opening instagram")
        elif "open chatgpt" in c.lower():
            webbrowser.open("https://openai.com/index/chatgpt/")
            self.speak("opening chatgpt")
        elif "open snapchat" in c.lower():
            webbrowser.open("https://www.snapchat.com/")
            self.speak("opening snapchat")
        elif "open godaddy" in c.lower():
            webbrowser.open("https://www.godaddy.com")
            self.speak("opening godaddy")
        elif "open twitter" in c.lower():
            webbrowser.open("https://x.com/?lang=en")
            self.speak("opening twitter")
        elif "open wikipedia" in c.lower():
            webbrowser.open("https://www.wikipedia.com")
            self.speak("opening wikipedia")
        elif "open gmail" in c.lower():
            webbrowser.open("https://mail.google.com/mail/")
            self.speak("opening gmail")
        elif "open amazon" in c.lower():
            webbrowser.open("https://www.amazon.com")
            self.speak("opening amazon")
        elif "open flipkart" in c.lower():
            webbrowser.open("https://www.flipkart.com/")
            self.speak("opening flipkart")
        elif "open myntra" in c.lower():
            webbrowser.open("https://www.myntra.com/")
            self.speak("opening myntra")
        elif "open meesho" in c.lower():
            webbrowser.open("https://www.meesho.com/")
            self.speak("opening meesho")
        elif "open playstore" in c.lower():
            webbrowser.open("https://play.google.com/store/games?hl=en")
            self.speak("opening playstore")
        elif "open spotify" in c.lower():
            webbrowser.open("https://open.spotify.com/")
            self.speak("opening spotify")
        elif "open gpay" in c.lower():
            webbrowser.open("https://pay.google.com/")
            self.speak("opening gpay")
        elif "open phonepe" in c.lower():
            webbrowser.open("https://www.phonepe.com/")
            self.speak("opening phonepe")
        elif "open paytm" in c.lower():
            webbrowser.open("https://paytm.com/")
            self.speak("opening paytm")
        elif "open  bhim upi" in c.lower():
            webbrowser.open("https://www.bhimupi.org.in/")
            self.speak("opening bhim upi")
        elif "open yono sbi" in c.lower():
            webbrowser.open("https://yonobusiness.sbi/")
            self.speak("opening yono sbi")
        elif "open mobikwik" in c.lower():
            webbrowser.open("https://www.mobikwik.com/")
            self.speak("opening mobikwik")
        elif "open telegram" in c.lower():
            webbrowser.open("https://web.telegram.org/")
            self.speak("opening telegram")
        elif "open mx player" in c.lower():
            webbrowser.open("https://www.mxplayer.in/")
            self.speak("opening mx player")
        elif "open netflix" in c.lower():
            webbrowser.open("https://www.netflix.com/")
            self.speak("opening netflix")
        elif "open prime video" in c.lower():
            webbrowser.open("https://www.primevideo.com/")
            self.speak("opening prime video")
        elif "open hotstar" in c.lower():
            webbrowser.open("https://www.hotstar.com/in")
            self.speak("opening hotstar")
        elif "open sonyliv" in c.lower():
            webbrowser.open("https://www.sonyliv.com/")
            self.speak("opening sonyliv")
        elif "open zee5" in c.lower():
            webbrowser.open("https://www.zee5.com/")
            self.speak("opening zee5")
        elif "open altbalaji" in c.lower():
            webbrowser.open("https://altt.co.in/")
            self.speak("opening altbalaji")
        elif "open zerodha kite" in c.lower():
            webbrowser.open("https://kite.zerodha.com/")
            self.speak("opening zerodha kite")
        elif "open upstocks" in c.lower():
            webbrowser.open("https://upstox.com/")
            self.speak("opening upstocks")
        elif "open angel one" in c.lower():
            webbrowser.open("https://www.angelone.in/")
            self.speak("opening angel one")
        elif "open groww" in c.lower():
            webbrowser.open("https://groww.in/")
            self.speak("opening groww")
        elif "open icici direct" in c.lower():
            webbrowser.open("https://www.icicidirect.com/")
            self.speak("opening icici direct")
        elif "open hdfc Securities" in c.lower():
            webbrowser.open("https://www.hdfcsec.com/")
            self.speak("opening hdfc Securities")
        elif "open kotak securities" in c.lower():
            webbrowser.open("https://www.kotaksecurities.com/")
            self.speak("opening  kotak securities")
        elif "open motilal oswal" in c.lower():
            webbrowser.open("https://www.motilaloswal.com/")
            self.speak("opening motilal oswal")
        elif "open aadhar" in c.lower():
            webbrowser.open("https://uidai.gov.in/")
            self.speak("opening aadhar")
        elif "open umang" in c.lower():
            webbrowser.open("https://web.umang.gov.in/")
            self.speak("opening umang")
        elif "open digilocker" in c.lower():
            webbrowser.open("https://www.digilocker.gov.in/")
            self.speak("opening digilocker")
        elif "open Railway IRCTC" in c.lower():
            webbrowser.open("https://www.irctc.co.in/")
            self.speak("opening Railway IRCTC")
        elif "open pm kisan" in c.lower():
            webbrowser.open("https://pmkisan.gov.in/")
            self.speak("opening pm kisan")
        elif "open mygov" in c.lower():
            webbrowser.open("https://mygov.in/")
            self.speak("opening mygov")
        elif "open msrtc" in c.lower():
            webbrowser.open("https://msrtc.maharashtra.gov.in/")
            self.speak("opening msrtc")
        elif "open ladki bahin yojana" in c.lower():
            webbrowser.open("https://ladakibahin.maharashtra.gov.in/")
            self.speak("opening ladki bahin yojana")
        elif "open parivahan" in c.lower():
            webbrowser.open("https://parivahan.gov.in/")
            self.speak("opening parivahan")
        elif "open hdfc" in c.lower():
            webbrowser.open("https://www.hdfcbank.com/")
            self.speak("opening hdfc")
        elif "open icici" in c.lower():
            webbrowser.open("https://www.icicibank.com/")
            self.speak("opening icici")
        elif "open axis bank" in c.lower():
            webbrowser.open("https://www.axisbank.com/")
            self.speak("opening axis bank")
        elif "open kotak" in c.lower():
            webbrowser.open("https://www.kotak.com/")
            self.speak("opening kotak")
        elif "open tata motors" in c.lower():
            webbrowser.open("https://www.tatamotors.com/")
            self.speak("opening  tata motors")
        elif "open mahindra" in c.lower():
            webbrowser.open("https://www.mahindra.com/")
            self.speak("opening mahindra")
        elif "open maruti suzuki" in c.lower():
            webbrowser.open("https://www.marutisuzuki.com/")
            self.speak("opening maruti suzuki")
        elif "open hyundai" in c.lower():
            webbrowser.open("https://www.hyundai.com/in/en")
            self.speak("opening hyundai")
        elif "open honda" in c.lower():
            webbrowser.open("https://www.honda2wheelersindia.com/")
            self.speak("opening honda")
        elif "open bajaj " in c.lower():
            webbrowser.open("https://www.bajajauto.com/")
            self.speak("opening bajaj")
        elif "open tvs motor" in c.lower():
            webbrowser.open("https://www.tvsmotor.com/")
            self.speak("opening tvs motor")
        elif "open ashok leyland" in c.lower():
            webbrowser.open("https://www.ashokleyland.com/")
            self.speak("opening ashok leyland")
        elif "open force motors" in c.lower():
            webbrowser.open("https://forcemotors.com/")
            self.speak("opening force motors")
        elif "open vvit" in c.lower():
            self.speak("opening vvit paal official website")
            webbrowser.open("https://vvitpal.in/")
        elif "open truecaller" in c.lower():
            webbrowser.open("https://www.truecaller.com/")
            self.speak("opening ")
        elif "open calculator" in c.lower():
            webbrowser.open("https://www.desmos.com/scientific")
            self.speak("opening calculator")
        elif "open calendar" in c.lower():
            webbrowser.open("https://calendar.google.com/calendar/u/0/r")
            self.speak("opening calendar")
        elif "open google maps" in c.lower():
            webbrowser.open("https://maps.google.com/")
            self.speak("opening google maps")
        elif "open google lens" in c.lower():
            webbrowser.open("https://lens.google/")
            self.speak("opening google lens")
        elif "open drive" in c.lower():
            webbrowser.open("https://drive.google.com/drive/my-drive")
            self.speak("opening drive")
        elif "open pintrest" in c.lower():
            webbrowser.open("https://www.pinterest.com/")
            self.speak("opening pintrest")
        elif "open vs code" in c.lower():
            webbrowser.open("https://code.visualstudio.com/")
            self.speak("opening vs code")
        elif "open indian post" in c.lower():
            webbrowser.open("https://www.ippbonline.com/")
            self.speak("opening indian post")
        elif "open copilot" in c.lower():
            webbrowser.open("https://copilot.microsoft.com/")
            self.speak("opening copilot")
        elif "open w3schools" in c.lower():
            webbrowser.open("https://www.w3schools.com/")
            self.speak("opening w3schools")
        elif "open gemini" in c.lower():
            webbrowser.open("https://gemini.google.com/?hl=en-IN")
            self.speak("opening gemini")
        elif "open photos" in c.lower():
            webbrowser.open("https://photos.google.com/?pli=1")
            self.speak("opening photos")
        elif "open microsoft" in c.lower():
            webbrowser.open("https://www.microsoft.com/en-in")
            self.speak("opening microsoft")
        elif "open adobe" in c.lower():
            webbrowser.open("https://www.adobe.com/in/")
            self.speak("opening adobe")
        elif "open ibm" in c.lower():
            webbrowser.open("https://www.ibm.com/in-en")
            self.speak("opening ibm")
        elif "open accenture" in c.lower():
            webbrowser.open("https://www.accenture.com/us-en")
            self.speak("opening accenture")
        elif "open wipro" in c.lower():
            webbrowser.open("https://www.wipro.com/")
            self.speak("opening wipro")
        elif "open allstate" in c.lower():
            webbrowser.open("https://www.allstate.com/")
            self.speak("opening allstate")
        elif "open tesla" in c.lower():
            webbrowser.open("https://www.tesla.com/")
            self.speak("opening tesla")
        elif "open infosys" in c.lower():
            webbrowser.open("https://www.infosys.com/")
            self.speak("opening infosys")
        elif "open tcs" in c.lower():
            webbrowser.open("https://www.tcs.com/")
            self.speak("opening tcs")
        elif "open dominos" in c.lower():
            webbrowser.open("https://pizzaonline.dominos.co.in/")
            self.speak("opening  dominos")
        elif "open burger king" in c.lower():
            webbrowser.open("https://www.bk.com/")
            self.speak("opening burger king")
        elif "open mcdonalds" in c.lower():
            webbrowser.open("https://www.mcdonalds.com/us/en-us.html")
            self.speak("opening mcdonalds")
        elif "open starbuks" in c.lower():
            webbrowser.open("https://www.starbucks.com/")
            self.speak("opening starbuks")
        elif "open pizza hut" in c.lower():
            webbrowser.open("https://www.pizzahut.co.in/")
        elif "open pizza hut" in c.lower():
             self.speak("opening ")
        elif "open swiggy" in c.lower():
            webbrowser.open("https://www.swiggy.com/")
            self.speak("opening swiggy")
        elif "open zomato" in c.lower():
            webbrowser.open("https://www.zomato.com/")
            self.speak("opening zomato")
        elif "open uber" in c.lower():
            webbrowser.open("https://www.uber.com/in/en/")
            self.speak("opening uber")
        elif "open zepto" in c.lower():
            webbrowser.open("https://www.zeptonow.com/")
            self.speak("opening zepto")
        elif "open rapido" in c.lower():
            webbrowser.open("https://www.rapido.bike/")
            self.speak("opening rapido")
        elif "open redbus" in c.lower():
            webbrowser.open("https://www.redbus.in/")
            self.speak("opening redbus")
        elif "open google meet" in c.lower():
            webbrowser.open("https://meet.google.com/")
            self.speak("opening google meet")
        elif "open skype" in c.lower():
            webbrowser.open("https://www.skype.com/en/")
            self.speak("opening skype")
        elif "open picsart" in c.lower():
            webbrowser.open("https://picsart.com/")
            self.speak("opening picsart")
        elif "open lightroom" in c.lower():
            webbrowser.open("https://lightroom.adobe.com/")
            self.speak("opening lightroom")
        elif "open vn" in c.lower():
            webbrowser.open("https://www.vlognow.me/")
            self.speak("opening vn")
        elif "open capcut" in c.lower():
            webbrowser.open("https://www.capcut.com/fr-fr/")
            self.speak("opening  capcut")
        elif "open book my show" in c.lower():
            webbrowser.open("https://in.bookmyshow.com/")
            self.speak("opening book my show")
        elif "open big basket" in c.lower():
            webbrowser.open("https://www.bigbasket.com/")
            self.speak("opening big basket")
        elif "open blinkit" in c.lower():
            webbrowser.open("https://blinkit.com/")
            self.speak("opening blinkit")
        elif "open jio cinema" in c.lower():
            webbrowser.open("https://www.jiocinema.com/sports/ind-ire-commentary/live-score-commentary/3737650")
            self.speak("opening jio cinema")
        elif "open threads" in c.lower():
            webbrowser.open("https://www.threads.net/?hl=en")
            self.speak("opening threads")
        elif "open jiosavan" in c.lower():
            webbrowser.open("https://www.jiosaavn.com/")
            self.speak("opening jiosavan")
        elif "open boat" in c.lower():
            webbrowser.open(
                "https://www.boat-lifestyle.com/?srsltid=AfmBOooGrFsEwvkHU3PSufGENORzM-JW9ER_j2cbx-NHwrNsba74HOkD")
            self.speak("opening boat")
        elif "open fastrack" in c.lower():
            webbrowser.open("https://www.fastrack.in/")
            self.speak("opening fastrack")
        elif "open sharechat" in c.lower():
            webbrowser.open("https://sharechat.com/")
            self.speak("opening sharechat")
        elif "open titan" in c.lower():
            webbrowser.open(
                "https://www.google.com/aclk?sa=l&ai=DChcSEwjA-anB4NaLAxWk0RYFHfFaEnsYABABGgJ0bA&ae=2&aspm=1&co=1&ase=5&gclid=CjwKCAiA5eC9BhAuEiwA3CKwQlmcrFp0-uCHLbbTPvj0qFfs9DTnzWKWgUAc9GoX7o9LB8FzWxm7kBoCXGMQAvD_BwE&sig=AOD64_1iaCL0v4mbdBY_kTLpMBQeJLhzSg&q&adurl&ved=2ahUKEwiKzKHB4NaLAxVAsVYBHXm5NtoQ0Qx6BAgIEAE")
            self.speak("opening ")
        elif "open gshock" in c.lower():
            webbrowser.open("https://gshock.casio.com/in/")
            self.speak("opening titan")
        elif "open casio" in c.lower():
            webbrowser.open("https://www.casio.com/in/watches/")
            self.speak("opening casio")
        elif "open olx" in c.lower():
            webbrowser.open("https://www.olx.in/en-in/")
            self.speak("opening olx")
        elif "open oyo" in c.lower():
            webbrowser.open(
                "https://www.google.com/aclk?sa=l&ai=DChcSEwj0__eE4daLAxWcpGYCHen1Eo0YABAAGgJzbQ&ae=2&aspm=1&co=1&ase=5&gclid=CjwKCAiA5eC9BhAuEiwA3CKwQqMMcwtEbfuU6AABaxE_vmnD1v0vjVg6KPPuMoIg9F87aKWXC4820hoC2I8QAvD_BwE&sig=AOD64_37D5NkZWUULNtcS7AZCj2AkXEzUg&q&adurl&ved=2ahUKEwj89--E4daLAxXR1jgGHfiXIRAQ0Qx6BAgIEAE")
            self.speak("opening oyo")
        elif "open lenskart" in c.lower():
            webbrowser.open(
                "https://www.google.com/aclk?sa=l&ai=DChcSEwisifyR4daLAxXJqGYCHRTpA40YABALGgJzbQ&ae=2&aspm=1&co=1&ase=5&gclid=CjwKCAiA5eC9BhAuEiwA3CKwQt5ni-MUvSuSgpZQmPKgzR7LwsPpdirDOIxiJk_Vsg9HzHEunFVuLBoCeKwQAvD_BwE&sig=AOD64_0GQM5pNaQnMIoyDrBAgEcIIRRI4A&q&adurl&ved=2ahUKEwiQhPSR4daLAxV51jgGHa1RM0AQ0Qx6BAgJEAE")
            self.speak("opening lenskart")
        elif "open mamaearth" in c.lower():
            webbrowser.open(
                "https://www.google.com/aclk?sa=l&ai=DChcSEwjiyKek4daLAxVOo2YCHbAaASUYABAGGgJzbQ&ae=2&aspm=1&co=1&ase=5&gclid=CjwKCAiA5eC9BhAuEiwA3CKwQtg81rbinZJnnqs0PyKrr70tTNZF7wNrTOuFekXFoCdK_txuy28e8xoCRYgQAvD_BwE&sig=AOD64_0H1RXeU-7IBSmt6r9NinSf5RUl-Q&q&adurl&ved=2ahUKEwiYq6Gk4daLAxVjxDgGHYnTMdwQ0Qx6BAgJEAE")
            self.speak("opening mamaearth")
        elif "open ola" in c.lower():
            webbrowser.open("https://www.olacabs.com/")
            self.speak("opening ola")
        elif "open jaguar" in c.lower():
            webbrowser.open(
                "https://www.google.com/aclk?sa=l&ai=DChcSEwja0JLF4daLAxVYF4MDHRpSC9AYABAAGgJzZg&co=1&ase=2&gclid=CjwKCAiA5eC9BhAuEiwA3CKwQkP8g7LSvmZ-fSz-2AmIZZp80hUJg2xjZE2qHoVK8ZNTUHnBm2fpABoC0xYQAvD_BwE&sig=AOD64_1aEZ3-qllHMAfXk_TAArut9Z307A&q&nis=4&adurl&ved=2ahUKEwiShIrF4daLAxU4y6ACHcjNHJ8Q0Qx6BAgUEAQ")
            self.speak("opening  jaguar")
        elif "open omega" in c.lower():
            webbrowser.open("https://www.omegawatches.com/")
            self.speak("opening omega")
        elif "open rolex" in c.lower():
            webbrowser.open(
                "https://www.google.com/aclk?sa=l&ai=DChcSEwjC-oPg4daLAxXZpWYCHZOMKrEYABAKGgJzbQ&co=1&ase=2&gclid=CjwKCAiA5eC9BhAuEiwA3CKwQhAyg8EiRmxC2-RPuIm5H1NQPXhcb55QHQZHLNGfQWrZDpo6-FE2sRoCJmwQAvD_BwE&sig=AOD64_0DCl1mrkZVEQFswa03XZ6x24fdNw&q&nis=4&adurl&ved=2ahUKEwjc7fzf4daLAxV64zgGHTeSHUgQ0Qx6BAgEEAE")
            self.speak("opening  rolex")
        elif "open noise" in c.lower():
            webbrowser.open(
                "https://www.google.com/aclk?sa=l&ai=DChcSEwj-ksS14taLAxVGqWYCHWOiGfsYABADGgJzbQ&ae=2&aspm=1&co=1&ase=5&gclid=CjwKCAiA5eC9BhAuEiwA3CKwQhIzqYc1MK-DNqeKYYaz_MuhCrubU9Iz3j1HeWbXWay9VWB_8iwPdhoCMXgQAvD_BwE&sig=AOD64_14L_wCWP5MawrqjeswWB97Tii_eg&q&adurl&ved=2ahUKEwi_3b214taLAxWK3DgGHcZzI2UQ0Qx6BAgJEAE")
            self.speak("opening noise")
        elif "open weather and radar" in c.lower():
            webbrowser.open("https://www.weatherandradar.in/")
            self.speak("opening weather and radar")
        elif "open adidas" in c.lower():
            webbrowser.open(
                "https://www.google.com/aclk?sa=l&ai=DChcSEwjqsebR4taLAxXVuksFHZbiMu0YABAKGgJzZg&ae=2&aspm=1&co=1&ase=5&gclid=CjwKCAiA5eC9BhAuEiwA3CKwQph2BQHobUoMKD9ZDkIMvaDSqPuzAXJIRNKnFgAxU9tqZBzdTV-bwBoCjRsQAvD_BwE&sig=AOD64_05xxgkH6h9PXRc96XIfZ2-zxavLg&q&adurl&ved=2ahUKEwig-97R4taLAxX5xTgGHeR5NL0Q0Qx6BAgIEAE")
            self.speak("opening adidas")
        elif "open dafit" in c.lower():
            webbrowser.open("https://play.google.com/store/apps/details?id=com.crrepa.band.dafit&hl=en_IN")
            self.speak("opening dafit")
        elif "open nike" in c.lower():
            webbrowser.open("https://www.nike.com/in/")
            self.speak("opening nike")
        elif "open sega" in c.lower():
            webbrowser.open("https://www.segashoes.com/")
            self.speak("opening sega")
        elif "open asian" in c.lower():
            webbrowser.open(
                "https://www.google.com/aclk?sa=l&ai=DChcSEwiP5Jqa49aLAxVVrmYCHQhzLYkYABAEGgJzbQ&ae=2&aspm=1&co=1&ase=5&gclid=CjwKCAiA5eC9BhAuEiwA3CKwQqwwSjjLgBIAPusy_-flkn7FXhu9uD_JguJOqafTDHO6xhHahb-44hoCKpcQAvD_BwE&sig=AOD64_1eJbtJnGQSH61JASSsMgB3PlnW0g&q&adurl&ved=2ahUKEwjC6ZOa49aLAxXnxTgGHfCCDVUQ0Qx6BAgJEAE")
            self.speak("opening asian")
        elif "open amazon alexa" in c.lower():
            webbrowser.open("https://alexa.amazon.com/")
            self.speak("opening amazon alexa")
        elif "open kfc" in c.lower():
            webbrowser.open("https://online.kfc.co.in/")
            self.speak("opening kfc")
        elif "open tataplay" in c.lower():
            webbrowser.open(
                "https://www.google.com/aclk?sa=l&ai=DChcSEwj80sfI49aLAxWnpGYCHUD_Gb8YABAAGgJzbQ&co=1&ase=2&gclid=CjwKCAiA5eC9BhAuEiwA3CKwQoVurg35jikst0n3bMAPR0cIj5I0_vR5lacZuKkZofzt3V4oNiY3sRoCv00QAvD_BwE&sig=AOD64_2GsTU9RyDEeijI69SbAtbtxXQf5w&q&nis=4&adurl&ved=2ahUKEwjK68DI49aLAxX11TgGHWYkCKkQ0Qx6BAgIEAE")
            self.speak("opening tataplay")
        elif "open airtel" in c.lower():
            webbrowser.open("https://www.airtel.in/")
            self.speak("opening airtel")
        elif "open vi" in c.lower():
            webbrowser.open("https://www.myvi.in/")
            self.speak("opening vi")
        elif "open jio" in c.lower():
            webbrowser.open("https://www.jio.com/")
            self.speak("opening jio")
        elif "open bsnl" in c.lower():
            webbrowser.open("https://bsnl.co.in/")
            self.speak("opening bsnl")
        elif "open samsung" in c.lower():
            webbrowser.open(
                "https://www.google.com/aclk?sa=l&ai=DChcSEwjKhKua5NaLAxU8yjwCHeFhBSQYABABGgJzZg&ae=2&aspm=1&co=1&ase=5&gclid=CjwKCAiA5eC9BhAuEiwA3CKwQn_1L64EuMY91t-NsQpNrYeh5orbInKcTlQeq8tUURi7D9qhP8E4CBoChZ0QAvD_BwE&sig=AOD64_1k45CpiPpmrruA8In2zN7Jg1ozfg&q&adurl&ved=2ahUKEwjU_aCa5NaLAxXs4zgGHUAkAc4Q0Qx6BAgIEAE")
            self.speak("opening samsung")
        elif "open vivo" in c.lower():
            webbrowser.open(
                "https://www.google.com/aclk?sa=l&ai=DChcSEwjpnP2x5NaLAxV-EYMDHYpXCJYYABAGGgJzZg&ae=2&aspm=1&co=1&ase=5&gclid=CjwKCAiA5eC9BhAuEiwA3CKwQpE0C4o33__Cb9JHfB6NAik07FQMnHytYs5_OZ5TsV09E-KeCNx9AhoCTRoQAvD_BwE&sig=AOD64_2MWbm2oEP4hcGjrBVvGsviv6NLbQ&q&adurl&ved=2ahUKEwjkw_ax5NaLAxW44DgGHVDaNawQ0Qx6BAgJEAE")
            self.speak("opening vivo")
        elif "open oppo" in c.lower():
            webbrowser.open(
                "https://www.google.com/aclk?sa=l&ai=DChcSEwiOhoq95NaLAxXryDwCHZ6FNNwYABAIGgJzZg&ae=2&aspm=1&co=1&ase=5&gclid=CjwKCAiA5eC9BhAuEiwA3CKwQhq2LuaLgkFpZu4Q54reKkHSP4y4yZ8R81fLo5l-YTOtxSnBItk_QBoCnAAQAvD_BwE&sig=AOD64_2anTdSBQWascmps6ACp8KNbbVRQw&q&adurl&ved=2ahUKEwj8pYO95NaLAxVkzjgGHbhbBR8Q0Qx6BAgQEAE")
            self.speak("opening oppo")
        elif "open one plus" in c.lower():
            webbrowser.open(
                "https://www.google.com/aclk?sa=l&ai=DChcSEwiuocHL5NaLAxUZlEsFHWlDG38YABAFGgJzZg&ae=2&aspm=1&co=1&ase=5&gclid=CjwKCAiA5eC9BhAuEiwA3CKwQqfBwizNIua4NJGiZy3NhluL9IONTsbtdk-mqrh7mqOgfQfof9AInhoCXJAQAvD_BwE&sig=AOD64_3N1yTdU4Fn3Hb-qBmkWoSDiYnaaQ&q&adurl&ved=2ahUKEwiijrrL5NaLAxXh2TgGHcdiGjMQ0Qx6BAgIEAE")
            self.speak("opening one plus")
        elif "open redmi" in c.lower():
            webbrowser.open("https://www.mi.com/in/?srsltid=AfmBOorEzqx8qNpYJeJsFb4oDe1AAS6yoRbKePai8GGT8kZY8gm48IQy")
            self.speak("opening redmi")
        elif "open xiaomi" in c.lower():
            webbrowser.open("https://www.mi.com/in/?srsltid=AfmBOorEzqx8qNpYJeJsFb4oDe1AAS6yoRbKePai8GGT8kZY8gm48IQy")
            self.speak("opening xiaomi")
        elif "open nothing phone" in c.lower():
            webbrowser.open("https://in.nothing.tech/")
            self.speak("opening nothing phone")
        elif "open nokia" in c.lower():
            webbrowser.open("https://www.nokia.com/")
            self.speak("opening nokia")
        elif "open tecno" in c.lower():
            webbrowser.open("https://www.tecno-mobile.com/")
            self.speak("opening tecno")
        elif "open motorola" in c.lower():
            webbrowser.open("https://motorola.com/")
            self.speak("opening motorola")
        elif "open apple" in c.lower():
            webbrowser.open(
                "https://www.google.com/aclk?sa=l&ai=DChcSEwi9mMHP5daLAxWNqGYCHX3JPIkYABAAGgJzbQ&ae=2&aspm=1&co=1&ase=5&gclid=CjwKCAiA5eC9BhAuEiwA3CKwQvUcb7VAtLu2l54vEAGw4HjCCfQTMjo2HLnK-i36vALPPYLBXniOJBoCTrYQAvD_BwE&sig=AOD64_16oaRHlrBmwg0LykKwB0xP_6lDgA&q&adurl&ved=2ahUKEwjj37jP5daLAxXQTmwGHT6_PXUQ0Qx6BAgIEAE")
            self.speak("opening apple")
        elif "open puma" in c.lower():
            webbrowser.open(
                "https://www.google.com/aclk?sa=l&ai=DChcSEwjkmNXc5daLAxVYq2YCHQv5H9EYABACGgJzbQ&ae=2&aspm=1&co=1&ase=5&gclid=CjwKCAiA5eC9BhAuEiwA3CKwQq0q63bMGQ4lXle1JJbxn6qIIUY25buL-QjXrsrsFCIIHFy7cC5x0xoCByAQAvD_BwE&sig=AOD64_2zv7hGxscJUEk8ZfTDo1Xw6TXL3Q&q&adurl&ved=2ahUKEwjT3s3c5daLAxVERmcHHU7mL-UQ0Qx6BAgIEAE")
            self.speak("opening puma")
        elif "open woodland" in c.lower():
            webbrowser.open(
                "https://www.google.com/aclk?sa=l&ai=DChcSEwiW3rLz5daLAxU0DIMDHVt0Ib0YABAKGgJzZg&ae=2&aspm=1&co=1&ase=5&gclid=CjwKCAiA5eC9BhAuEiwA3CKwQqBxH-e5XbNUoOV68P1QJWHPiD0Q4KThGbX6wk8EY36IT0N6ReVg3RoCAegQAvD_BwE&sig=AOD64_13YNGzAsWktB5_f_-Ng_TBFgqK6Q&q&adurl&ved=2ahUKEwiykKzz5daLAxXLXmwGHQyPBSEQ0Qx6BAgJEAE")
            self.speak("opening woodland")
        elif "open cashify" in c.lower():
            webbrowser.open(
                "https://www.google.com/aclk?sa=l&ai=DChcSEwimlouE5taLAxUMqmYCHYPiEbkYABACGgJzbQ&ae=2&aspm=1&co=1&ase=5&gclid=CjwKCAiA5eC9BhAuEiwA3CKwQgNaYdL5HU-nkSbleZ0eh_0sSIZwTGZgj7SMP3X_LeG8UjyTYsNsQRoCM8AQAvD_BwE&sig=AOD64_2ENLd_P2coz2gklRFMB1Lw4q7HeA&q&adurl&ved=2ahUKEwjt1oSE5taLAxX2RmwGHW67IQIQ0Qx6BAgIEAE")
            self.speak("opening ashify")
        elif "open zara" in c.lower():
            webbrowser.open("https://www.zara.com/")
            self.speak("opening zara")
        elif "open cotton king" in c.lower():
            webbrowser.open("https://cottonking.com/?srsltid=AfmBOorNtLvI63uAAPUC4tyqai8NjILV06GtbaaXIjRnF0xEnPbGN3Sm")
            self.speak("opening cotton king")
        elif "open raymond" in c.lower():
            webbrowser.open("https://www.raymond.in/")
            self.speak("opening raymond")
        elif "open hp laptop" in c.lower():
            webbrowser.open("https://www.hp.com/in-en/home.html")
            self.speak("opening hp laptop")
        elif "open reliance digital" in c.lower():
            webbrowser.open("https://www.reliancedigital.in/")
            self.speak("opening reliance digital")
        elif "open honor" in c.lower():
            webbrowser.open("https://www.honor.com/in/")
            self.speak("opening honor")
        elif "open dell" in c.lower():
            webbrowser.open(
                "https://www.google.com/aclk?sa=l&ai=DChcSEwjD6N-V-taLAxXXFoMDHaAlEJMYABAAGgJzZg&co=1&ase=2&gclid=CjwKCAiAiOa9BhBqEiwABCdG8-jXTUqBKuXi83T-kEuO9iLUXIjZrFgee3Q9QNMKePa73ilyz-daWRoC8Q8QAvD_BwE&sig=AOD64_3eQKzTDTkxM0_CYJyfPPftZFk2lQ&q&nis=4&adurl&ved=2ahUKEwiwx9eV-taLAxUN1jgGHdrWMEIQ0Qx6BAgIEAE")
            self.speak("opening dell")
        elif "open glowroad" in c.lower():
            webbrowser.open(
                "https://www.glowroad.com/?srsltid=AfmBOoraJRftp9ZLc6ld1Bfi8EIiP54pKyIfwTvmdBz6fL7DTExWp4hx")
            self.speak("opening glowroad")
        elif "open lenovo" in c.lower():
            webbrowser.open(
                "https://www.lenovo.com/in/en/?srsltid=AfmBOorKFbpyD2Y_bpESa0rgNQuMi55h8Fa4YwVfPt4QGRTuxcV4b_7m")
            self.speak("opening lenovo")
        elif "open acer" in c.lower():
            webbrowser.open(
                "https://www.google.com/aclk?sa=l&ai=DChcSEwiBs83G-taLAxWojEsFHUcpEHYYABAJGgJzZg&ae=2&aspm=1&co=1&ase=5&gclid=CjwKCAiAiOa9BhBqEiwABCdG88nQeKMBLc0ltNvArltW1kyYCln5G79si3F8M9GiG_ouYYFYxVWh-hoCslAQAvD_BwE&sig=AOD64_1pfz0r4F90gF8iV1qqO5eL08_JWA&q&adurl&ved=2ahUKEwjyusbG-taLAxV2yzgGHbv6IHoQ0Qx6BAgIEAE")
            self.speak("opening acer")
        elif "open lg" in c.lower():
            webbrowser.open(
                "https://www.google.com/aclk?sa=l&ai=DChcSEwi0n5DZ-taLAxXLyjwCHZ5QLEYYABAAGgJzZg&co=1&ase=2&gclid=CjwKCAiAiOa9BhBqEiwABCdG82yavBp3Ux7Vm4IFRYRBjsazpIWM_kzvTNkZvQySTWsmlJ6AMzOrshoCXeQQAvD_BwE&sig=AOD64_0ZqhHE74nufJe3CegiMmGHdwDk-g&q&nis=4&adurl&ved=2ahUKEwiXhojZ-taLAxW7oGMGHbaBH38Q0Qx6BAgLEAE")
            self.speak("opening lg")
        elif "open sony" in c.lower():
            webbrowser.open("https://www.sony.co.in/homepage")
            self.speak("opening sony")
        elif "open videocon" in c.lower():
            webbrowser.open("https://en.wikipedia.org/wiki/Videocon_Group")
            self.speak("opening videocon")
        elif "open micromax" in c.lower():
            webbrowser.open("https://micromaxinfo.com/")
            self.speak("opening micromax")
        elif "open ikea" in c.lower():
            webbrowser.open("https://www.ikea.com/in/en/")
            self.speak("opening  ikea")
        elif "open shopsy" in c.lower():
            webbrowser.open("https://www.shopsy.in/")
            self.speak("opening shopsy")
        elif "open ktm" in c.lower():
            webbrowser.open("https://www.ktm.com/")
            self.speak("opening  ktm")
        elif "open bmw" in c.lower():
            webbrowser.open("https://www.bmw.com/en/index.html")
            self.speak("opening bmw")
        elif "open hul" in c.lower():
            webbrowser.open("https://www.hul.co.in/")
            self.speak("opening hul")
        elif "open p and g" in c.lower():
            webbrowser.open("https://in.pg.com/")
            self.speak("opening p and g")
        elif "open adani wilmar" in c.lower():
            webbrowser.open("https://www.adaniwilmar.com/")
            self.speak("opening adani wilmar")
        elif "open cargil" in c.lower():
            webbrowser.open("https://www.cargill.co.in/en/about-cargill")
            self.speak("opening cargil")
        elif "open indigo" in c.lower():
            webbrowser.open("https://www.goindigo.in/")
            self.speak("opening indigo")
        elif "open indigo" in c.lower():
            webbrowser.open("https://www.godrej.com/")
            self.speak("opening indigo")
        elif "open mrf tyres" in c.lower():
            webbrowser.open("https://www.mrftyres.com/")
            self.speak("opening mrf tyres")
        elif "open air india" in c.lower():
            webbrowser.open(
                "https://www.google.com/aclk?sa=l&ai=DChcSEwiLsuau_daLAxU5Xw8CHV_iPD0YABAAGgJ0Yg&ae=2&aspm=1&co=1&ase=5&gclid=CjwKCAiAiOa9BhBqEiwABCdG85IUnSs7n9e6qFOop5-PXOtcXyRZr9eSzJRdqfgWoJmOn5g6pJgRthoCFVAQAvD_BwE&sig=AOD64_2tBOhKFN6ld0xiDYpZyx-pTaa0qA&q&adurl&ved=2ahUKEwj0kt2u_daLAxXasVYBHQR2PPgQ0Qx6BAgIEAE")
            self.speak("opening air india")
        elif "open comac" in c.lower():
            webbrowser.open("http://english.comac.cc/")
            self.speak("opening comac")
        elif "open lockwood aricraft" in c.lower():
            webbrowser.open("https://lockwood.aero/")
            self.speak("opening lockwood aricraft")
        elif "open mahindra aerospace" in c.lower():
            webbrowser.open("https://mahindraaerospace.com/")
            self.speak("opening  mahindra aerospace")
        elif "open nykaa" in c.lower():
            webbrowser.open(
                "https://www.google.com/aclk?sa=l&ai=DChcSEwjRh92N_taLAxVVo2YCHRyZK6wYABAAGgJzbQ&ae=2&aspm=1&co=1&ase=5&gclid=CjwKCAiAiOa9BhBqEiwABCdG85eP3Kjj2VlgoHyE7ovPkE6bxY2DQ23w_TMKjPIWFYEplIiZUxOebBoC24YQAvD_BwE&sig=AOD64_2fY9IgcBbHvT9eEJ0ZxfxRRegYQg&q&adurl&ved=2ahUKEwjlztaN_taLAxWr1TgGHcFNKCUQ0Qx6BAgJEAE")
            self.speak("opening  nykaa")
        elif "open dabur" in c.lower():
            webbrowser.open("https://www.dabur.com/")
            self.speak("opening dabur")
        elif "open britania industries" in c.lower():
            webbrowser.open("https://www.britannia.co.in/")
            self.speak("opening britania industries")
        elif "open nestle india" in c.lower():
            webbrowser.open("https://www.nestle.in/")
            self.speak("opening nestle india")
        elif "open marico" in c.lower():
            webbrowser.open("https://marico.com/")
            self.speak("opening marico")
        elif "open NDA" in c.lower():
            webbrowser.open("https://nda.nic.in/")
            self.speak("opening NDA")
        elif "open upsc" in c.lower():
            webbrowser.open("https://upsc.gov.in/")
            self.speak("opening upsc")
        elif "open mpsc" in c.lower():
            webbrowser.open("https://mpsc.gov.in/")
            self.speak("opening mpsc")
        elif "open lal bawta" in c.lower():
            webbrowser.open("https://mahabocw.in/")
            self.speak("opening lal bawta")
        elif "open bharatbenz" in c.lower():
            webbrowser.open("https://www.bharatbenz.com/")
            self.speak("opening bharatbenz")
        elif "open piaggo vehicals" in c.lower():
            webbrowser.open("https://piaggio-cv.co.in/")
            self.speak("opening piaggo vehicals")
        elif "open Batu university" in c.lower():
            webbrowser.open("https://dbatu.ac.in/")
            self.speak("opening Batu university")
        elif "open mumbai university" in c.lower():
            webbrowser.open("https://mu.ac.in/")
            self.speak("opening mumbai university")
        elif "open msbte" in c.lower():
            webbrowser.open("https://msbte.ac.in/")
            self.speak("opening msbte")
        elif "open oxford university" in c.lower():
            webbrowser.open("https://www.ox.ac.uk/")
            self.speak("opening oxford university")
        elif "open dyp university" in c.lower():
            webbrowser.open(
                "https://www.google.com/aclk?sa=l&ai=DChcSEwixxbLk_9aLAxXDpGYCHZCRDW0YABABGgJzbQ&ae=2&aspm=1&co=1&ase=5&gclid=CjwKCAiAiOa9BhBqEiwABCdG8xlDB3uyHRV44DNENu-SQw_a7Ox-yvId6WjtPmaRvhFv77VuUqvs3hoCtoMQAvD_BwE&sig=AOD64_3I0D0WfJgCLOK8YlqvBH7LhJg7QQ&q&adurl&ved=2ahUKEwiihark_9aLAxWowzgGHU2qNHIQ0Qx6BAgcEAE")
            self.speak("opening dyp university")
        elif "open mit university" in c.lower():
            webbrowser.open("https://www.mit.edu/")
            self.speak("opening mit university")
        elif "open parul university" in c.lower():
            webbrowser.open(
                "https://www.google.com/aclk?sa=l&ai=DChcSEwikv66GgNeLAxWxqmYCHXVaDJcYABAAGgJzbQ&ae=2&aspm=1&co=1&ase=5&gclid=CjwKCAiAiOa9BhBqEiwABCdG8xxIBzMzGNfDbUtf7gqvAEGqS--E_0DLYT0S6S_pO94Srio11pORfhoCecsQAvD_BwE&sig=AOD64_1xniwAqKrCwrR1f3peSAXrY7wopw&q&adurl&ved=2ahUKEwjapqeGgNeLAxWRyjgGHT5ONfEQ0Qx6BAgUEAQ")
            self.speak("opening parul university")
        elif "open sanjay ghodawat university" in c.lower():
            webbrowser.open("https://www.sanjayghodawatuniversity.ac.in/")
            self.speak("opening sanjay ghodawat university")
        elif "open sanjay ghodawat institute" in c.lower():
            webbrowser.open("https://sginstitute.in/")
            self.speak("opening sanjay ghodawat institute")
        elif "open IIT bombay" in c.lower():
            webbrowser.open("https://www.iitb.ac.in/")
            self.speak("opening IIT bombay")
        elif "open IIT delhi" in c.lower():
            webbrowser.open("https://home.iitd.ac.in/")
            self.speak("opening IIT delhi")
        elif "open IIT madras" in c.lower():
            webbrowser.open("https://www.iitm.ac.in/")
            self.speak("opening IIT madras")
        elif "open IIT indore" in c.lower():
            webbrowser.open("https://www.iiti.ac.in/")
            self.speak("opening open IIT indore")
        elif "open IIT kharagpur" in c.lower():
            webbrowser.open("https://www.iitkgp.ac.in/")
            self.speak("opening  IIT kharagpur")
        elif "open IIT kanpur" in c.lower():
            webbrowser.open("https://www.iitk.ac.in/")
            self.speak("opening IIT kanpur")
        elif "open IIT nagpur" in c.lower():
            webbrowser.open("https://iiitn.ac.in/")
            self.speak("opening IIT nagpur")
        elif "open IIT" in c.lower():
            webbrowser.open("")
        elif "open KIT" in c.lower():
            webbrowser.open("")
        elif "open shivaji university" in c.lower():
            webbrowser.open("")
        elif "open goa university" in c.lower():
            webbrowser.open("")
        elif "open savitribai phule university" in c.lower():
            webbrowser.open("")
        elif "open crocs" in c.lower():
            webbrowser.open("")
        elif "open twills" in c.lower():
            webbrowser.open("")
        elif "open bolt" in c.lower():
            webbrowser.open("")
        elif "open skull" in c.lower():
            webbrowser.open("")
        elif "open mahavitaran" in c.lower():
            webbrowser.open("")
        elif "open yt music" in c.lower():
            webbrowser.open("")
        elif "open ather energy" in c.lower():
            webbrowser.open("")
        elif "open parle" in c.lower():
            webbrowser.open("")
        elif "open revolt" in c.lower():
            webbrowser.open("")
        elif "open oben" in c.lower():
            webbrowser.open("")
        elif "open komaki" in c.lower():
            webbrowser.open("")
        elif "open okinava" in c.lower():
            webbrowser.open("")
        elif "open pure ev" in c.lower():
            webbrowser.open("")
        elif "open Dmart" in c.lower():
            webbrowser.open("")
        elif "open star bazar" in c.lower():
            webbrowser.open("")
        elif "open decathlon" in c.lower():
            webbrowser.open("")
        elif "open royal enfield" in c.lower():
            webbrowser.open("")
        elif "open kawasaki" in c.lower():
            webbrowser.open("")
        elif "open beneli" in c.lower():
            webbrowser.open("")
        elif "open aprila" in c.lower():
            webbrowser.open("")
        elif "open ducati" in c.lower():
            webbrowser.open("")
        elif "open harley davidson" in c.lower():
            webbrowser.open("")
        elif "open jawa" in c.lower():
            webbrowser.open("")
        elif "open zudio" in c.lower():
            webbrowser.open("")
        elif "open trends" in c.lower():
            webbrowser.open("")
        elif "open kia" in c.lower():
            webbrowser.open("")
        elif "open renault" in c.lower():
            webbrowser.open("")
        elif "open skoda" in c.lower():
            webbrowser.open("")
        elif "open toyota" in c.lower():
            webbrowser.open("")
        elif "open volkswagen" in c.lower():
            webbrowser.open("")
        elif "open nissan" in c.lower():
            webbrowser.open("")
        elif "open audi" in c.lower():
            webbrowser.open("")
        elif "open bentley" in c.lower():
            webbrowser.open("")
        elif "open lexus" in c.lower():
            webbrowser.open("")
        elif "open jeep" in c.lower():
            webbrowser.open("")
        elif "open lamborgini" in c.lower():
            webbrowser.open("")
        elif "open microsoft EDGE" in c.lower():
            webbrowser.open("C:\ProgramData\Microsoft\Windows\Start Menu\Programs\Microsoft Edge.lnk")
        elif "open microsoft excel" in c.lower():
            webbrowser.open("C:\ProgramData\Microsoft\Windows\Start Menu\Programs\Excel.lnk")
        elif "open microsoft powerpoint" in c.lower():
            webbrowser.open("C:\ProgramData\Microsoft\Windows\Start Menu\Programs\PowerPoint.lnk")
        elif "open microsoft access" in c.lower():
            webbrowser.open("C:\ProgramData\Microsoft\Windows\Start Menu\Programs\Access.lnk")
        elif "open microsoft onenote" in c.lower():
            webbrowser.open("C:\ProgramData\Microsoft\Windows\Start Menu\Programs\OneNote.lnk")
        elif "open microsoft outlook" in c.lower():
            webbrowser.open("C:\ProgramData\Microsoft\Windows\Start Menu\Programs\Outlook.lnk")
        elif "open microsoft word" in c.lower():
            webbrowser.open("C:\ProgramData\Microsoft\Windows\Start Menu\Programs\Word.lnk")
        elif "open microsoft publisher" in c.lower():
            webbrowser.open("C:\ProgramData\Microsoft\Windows\Start Menu\Programs\Word.lnk")
        elif "open google forms" in c.lower():
            webbrowser.open("https://docs.google.com/forms/")
        elif "open notepad" in c.lower():
            webbrowser.open("C:\Windows\System32\notepad.exe")
        elif "open " in c.lower():
            webbrowser.open("")
        elif "open " in c.lower():
            webbrowser.open("")
        elif "open " in c.lower():
            webbrowser.open("")
        elif "open " in c.lower():
            webbrowser.open("")
        elif "open " in c.lower():
            webbrowser.open("")
        elif "open " in c.lower():
            webbrowser.open("")
        elif "open " in c.lower():
            webbrowser.open("")
        elif "open " in c.lower():
            webbrowser.open("")
        elif "open " in c.lower():
            webbrowser.open("")
        elif "open " in c.lower():
            webbrowser.open("")
        elif "open " in c.lower():
            webbrowser.open("")
        elif "open " in c.lower():
            webbrowser.open("")
        elif "open " in c.lower():
            webbrowser.open("")
        elif "open " in c.lower():
            webbrowser.open("")
        elif "open " in c.lower():
            webbrowser.open("")
        elif "open " in c.lower():
            webbrowser.open("")
        elif "open " in c.lower():
            webbrowser.open("")
        elif "open " in c.lower():
            webbrowser.open("")
        elif "open " in c.lower():
            webbrowser.open("")
        elif "open " in c.lower():
            webbrowser.open("")
        elif "open " in c.lower():
            webbrowser.open("")
        elif "open " in c.lower():
            webbrowser.open("")
        elif "open " in c.lower():
            webbrowser.open("")
        elif "open " in c.lower():
            webbrowser.open("")
        elif "open " in c.lower():
            webbrowser.open("")
        elif c.lower().startswith("play"):
            song = c.lower().split(" ")[1]
            link = musicLibrary.music[song]
            webbrowser.open(link)

        elif "todays news" in c.lower():
            r = requests.get(f"https://newsapi.org/v2/top-headlines?country=in&apiKey={newsapi}")
            if r.status_code == 200:
                # Parse the JSON response
                data = r.json()

                # Extract the articles
                articles = data.get('articles', [])

                # Print the headlines
                for article in articles:
                    self.speak(article['title'])

        elif "minimize window" in c.lower():  # ERROR OCCURED!!!
            pyautogui.hotkey('win', 'down')  # Minimize current window
            self.speak("Window minimized.")
        elif "maximize window" in c.lower():
            pyautogui.hotkey('win', 'up')  # Maximize current window
            self.speak("Window maximized.")
        elif "close window" in c.lower():
            pyautogui.hotkey('alt', 'f4')  # Close current window (or Ctrl+Shift+Q for some apps)
            self.speak("Window closed.")
        elif "close tab" in c.lower():
            pyautogui.hotkey('ctrl', 'w')  # closes the current tab
            self.speak("Tab closed.")
        else:
            output = self.aiProcess(c)
            self.speak(output)
        # self.speak("Processing command...")
        #     self.command_log.append(f"Command: {c}")

  def listen_for_command(self):
        recognizer = sr.Recognizer()

        with sr.Microphone() as source:
            self.status_label.setText("🔵 Listening for 'Jarvis'...")

            while True:  # Keep listening indefinitely
                try:
                    audio = recognizer.listen(source, timeout=5, phrase_time_limit=3)
                    word = recognizer.recognize_google(audio).lower()

                    if "jarvis" in word:  # Wake word detected
                        self.speak('Yes, how may I assist you?')
                        self.status_label.setText("🟢 Jarvis Activated. Speak your command.")

                        while True:  # Continuous command processing
                            try:
                                self.status_label.setText("🎤 Listening for command...")
                                audio = recognizer.listen(source)
                                command = recognizer.recognize_google(audio).lower()

                                if "stop listening" in command:  # Exit condition
                                    self.speak("Shutting down")
                                    self.status_label.setText("🔴 Stopped Listening")
                                    return

                                self.processCommand(command)  # Process command

                            except sr.UnknownValueError:
                                self.status_label.setText("❌ Could not understand. Try again.")
                            except sr.WaitTimeoutError:
                                self.status_label.setText("⏳ Listening timed out. Say 'Jarvis' to reactivate.")

                except sr.UnknownValueError:
                    self.status_label.setText("❌ Could not understand. Say 'Jarvis' to wake me.")
                except sr.WaitTimeoutError:
                    self.status_label.setText("⏳ Listening timed out. Say 'Jarvis' to reactivate.")

  def start_listening(self):
        threading.Thread(target=self.listen_for_command, daemon=True).start()

  def stop_listening(self):
        self.status_label.setText("🛑 Listening Stopped")

if __name__ == '__main__':
    app = QApplication(sys.argv)
    jarvis = HoloJarvisUI()
    jarvis.show()
    sys.exit(app.exec())