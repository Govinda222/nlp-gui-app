# NLPApp — Desktop NLP Suite

A lightweight desktop GUI application built with Python and Tkinter for performing core Natural Language Processing tasks—including **Sentiment Analysis**, **Named Entity Recognition (NER)**, and **Emotion Detection**—wrapped in an Object-Oriented user authentication flow.

## Features

- **User Authentication Flow:** Clean Login and Registration interface built using modular OOP screen switching.
- **Sentiment Analysis:** Classify input text polarity (Positive, Negative, Neutral).
- **Named Entity Recognition (NER):** Extract and categorize entities (People, Organizations, Locations) from raw text.
- **Emotion Detection:** Identify underlying emotional tone in user-provided text.
- **Custom Desktop UI:** Styled Tkinter interface with custom application branding (`favicon.ico`).

## Tech Stack

- **Language:** Python 3.13
- **GUI Framework:** Tkinter (`tkinter`)
- **Architecture:** Object-Oriented Programming (OOP)
- **Version Control:** Git & GitHub

## Project Structure

```text
nlp-gui-app/
├── app.py                 # Main application entry point & OOP GUI controller
├── resources/
│   └── favicon.ico        # Custom desktop window icon
├── .gitignore             # Excludes .venv, __pycache__, .idea, and .env
└── README.md              # Project documentation