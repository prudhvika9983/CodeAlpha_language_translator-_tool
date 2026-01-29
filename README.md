 I am happy to share that Its an Artificial Intelligence task from @CodeAlpha that is  Language Translation Tool
Project Overview

The AI Language Translation Tool is a web-based application that allows users to translate text between multiple languages using a translation API. It provides a clean and intuitive interface with features like copy-to-clipboard and text-to-speech for enhanced usability.
This project demonstrates integration of Python (Flask), HTML, CSS, JavaScript, and a translation API, making it a full-stack AI-powered application.


Features

1. User-friendly interface to enter text and select source/target languages.
2. Translation API integration (LibreTranslate) for real-time translation.
3. Swap languages button to quickly switch source and target languages.
4. Copy button to copy translated text to clipboard.
5. Text-to-speech feature to read out translated text.
6. Loader animation while translation is processing.
7. Supports multiple languages including English, Hindi, Telugu, French, Spanish, et

Project Structure

language_translation/
│
├── translator.py           # Flask backend handling API requests
├── requirements.txt        # Python dependencies
│
├── templates/
│   └── index.html          # Frontend HTML
│
└── static/
    └── style.css           # Custom CSS for UI

Technologies Used

Backend: Python, Flask

Frontend: HTML, CSS, JavaScript

API: LibreTranslate (free translation API)

Other Features: Web Speech API (text-to-speech), clipboard functionality

Installation & Setup

1. Clone the repository
git clone <repository_url>
cd language_translation
2. Create a virtual environment (optional but recommended)
python -m venv venv
venv\Scripts\activate     # Windows
source venv/bin/activate  # Mac/Linux
3. Install required packages
pip install -r requirements.txt
4. Run the Flask app
python translator.py
5. Open in browser
http://127.0.0.1:5000

Usage

1. Enter the text you want to translate in the input box.
2. Select the source language and target language.
3. Click Translate → The translated text will appear in the output box.
4. Use the Copy button to copy translated text.
5. Use the Speak button to hear the translation aloud.
6. Click the Swap Languages button to switch source and target languages.

Future Enhancements

Integrate Google Translate API or Microsoft Translator API for more accurate translations.
Add speech-to-text input for hands-free translation.
Store translation history and allow users to save favorites.
Deploy online for public access using Heroku, Render, or Railway.
Add mobile-responsive design and dark/light mode options.



Chintala Prudhvika Reddy
AI & Full-stack Developer | Portfolio Project



