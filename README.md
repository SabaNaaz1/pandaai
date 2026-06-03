# Panda AI Voice Assistant 🐼🤖

Panda AI is a personalized desktop voice assistant developed in Python. It integrates advanced speech recognition, offline Windows native Text-to-Speech (TTS), and the OpenAI API (`gpt-4o-mini`) to create an interactive voice companion. 

Panda can listen to your voice commands, chat dynamically with context memory, open popular websites, and launch desktop utilities.

---

## ✨ Features
* 🎙️ **Ambient Noise Adaptive Voice Recognition:** Automatically adjusts for background fuzz to listen smoothly.
* 🧠 **Smart Conversational Engine:** Driven by OpenAI's cutting-edge language models for realistic interactions.
* 🖥️ **System Control:** Launch local tools like Windows Notepad effortlessly via voice.
* 🌐 **Web Automation:** Instantly hands off requests to open Google, YouTube, or Wikipedia in your default browser.
* 📁 **AI Logs:** Generates local text archives of your creative prompts.

---

## 🛠️ Tech Stack & Libraries
* **Language:** Python 3.13
* **Speech Recognition:** `speech_recognition` (Google Speech API wrapper)
* **Text-To-Speech:** `pywin32` (SAPI5 Windows Voice Engine)
* **AI Brain:** `openai` (v1.0+ Client Architecture)
* **Utilities:** `numpy`, `webbrowser`, `os`, `datetime`

---

## 🚀 Getting Started

### Prerequisites
Make sure you have an active Python environment and an OpenAI Developer Account with a generated API key.

### Installation

1. Clone this repository to your local machine:
   ```bash
   git clone [https://github.com/YOUR_GITHUB_USERNAME/PandaAI-Voice-Assistant.git](https://github.com/YOUR_GITHUB_USERNAME/PandaAI-Voice-Assistant.git)