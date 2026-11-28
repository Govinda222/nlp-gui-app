# NLPApp — Desktop NLP Suite

![Python](https://img.shields.io/badge/Python-3.13-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Tkinter](https://img.shields.io/badge/GUI-Tkinter-2C3E50?style=for-the-badge)
![Groq](https://img.shields.io/badge/Inference-Groq%20API-F55036?style=for-the-badge)
![License](https://img.shields.io/badge/License-MIT-green?style=for-the-badge)

A modular desktop Natural Language Processing (NLP) application built with **Python** and **Tkinter**, powered by the **Groq API** for near-instant inference. Designed using strict **Object-Oriented Programming (OOP)** principles, the application separates its GUI controller, authentication persistence layer, and API service layer into clean, independent modules.

---

## Key Features

- **Modular OOP Architecture:** Clean separation of concerns across UI (`app.py`), local database persistence (`mydb.py`), and NLP inference (`myapi.py`).
- **User Authentication Flow:** End-to-end registration and login validation backed by local JSON storage with input validation and dialog feedback.
- **Sentiment Analysis:** Classifies text polarity (*Positive*, *Negative*, *Neutral*) alongside confidence scores and concise reasoning.
- **Named Entity Recognition (NER):** Extracts and categorizes real-world entities (*Person*, *Organization*, *Location*, *Date*, *Product*) from unstructured text.
- **Emotion Detection:** Identifies underlying emotional tones (*Joy*, *Anger*, *Fear*, *Sadness*, *Surprise*, etc.) with percentage breakdowns.
- **Secure Secret Management:** Loads API credentials via `.env` environment variables using `python-dotenv` to keep keys out of version control.

---

## Architecture & Project Structure

```text
nlp-gui-app/
├── app.py                 # Main entry point & OOP Tkinter GUI controller
├── myapi.py               # Groq API wrapper for Sentiment, NER, and Emotion Analysis
├── mydb.py                # JSON-based persistence handler for user registration & login
├── requirements.txt       # Python package dependencies
├── resources/
│   └── favicon.ico        # Custom desktop application icon
├── .gitignore             # Excludes .venv, .env, db.json, __pycache__, and IDE files
└── README.md              # Project documentation
```

### How It Works
1. **Presentation Layer (`app.py`):** Manages dynamic screen transitions (Login $\rightarrow$ Register $\rightarrow$ Home Dashboard $\rightarrow$ NLP Analyzers) within a single Tkinter root window using widget lifecycle clearing (`pack_slaves()`).
2. **Persistence Layer (`mydb.py`):** Reads and writes user credentials (`email: [name, password]`) to a local `db.json` store while preventing duplicate account registrations.
3. **Inference Layer (`myapi.py`):** Connects to Groq's low-latency inference engine using task-specific system prompts to deliver structured plain-text NLP outputs directly into the GUI.

---

## Getting Started

### Prerequisites
- Python 3.10 or higher
- A free API key from [Groq Console](https://console.groq.com/)

### Installation

1. **Clone the repository:**
   ```bash
   git clone https://github.com/Govinda222/nlp-gui-app.git
   cd nlp-gui-app
   ```

2. **Create and activate a virtual environment:**
   ```bash
   python -m venv .venv

   # Windows (PowerShell):
   .\.venv\Scripts\activate

   # macOS / Linux:
   source .venv/bin/activate
   ```

3. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

4. **Configure environment variables:**
   Create a `.env` file in the root directory and add your Groq API key:
   ```env
   GROQ_API_KEY=your_groq_api_key_here
   ```

5. **Run the application:**
   ```bash
   python app.py
   ```

---

## Sample Inputs & Outputs

| NLP Module | Sample Input | Example Output |
| :--- | :--- | :--- |
| **Sentiment Analysis** | *"The new desktop interface is super responsive and makes analyzing feedback effortless."* | `Sentiment: Positive (96%)` — Praises responsiveness and ease of use. |
| **Named Entity Recognition** | *"Sundar Pichai announced that Google will open a new AI center in Bengaluru by December 2026."* | `Sundar Pichai -> Person`<br>`Google -> Organization`<br>`Bengaluru -> Location`<br>`December 2026 -> Date` |
| **Emotion Detection** | *"I finally passed my machine learning exam and got shortlisted for my dream internship!"* | `Joy / Excitement (95%)` — Expresses relief and celebration over academic and career milestones. |

---

## Roadmap

- [x] OOP Tkinter desktop interface with custom branding (`favicon.ico`)
- [x] User authentication flow with local JSON persistence (`mydb.py`)
- [x] Real-time Sentiment Analysis, NER, and Emotion Detection via Groq (`myapi.py`)
- [x] Environment-based API key security (`.env`) and `requirements.txt`
- [ ] Add multi-line `Text` input boxes for paragraph-level document analysis
- [ ] Package standalone Windows executable (`.exe`) via PyInstaller for GitHub Releases

## Demo

## Live Demo

[![Watch NLPApp Demo](https://img.shields.io/badge/▶_Watch_Full_Demo-Google_Drive-4285F4?style=for-the-badge&logo=googledrive&logoColor=white)](https://drive.google.com/file/d/1UbJp0xKSYKjCtL7DOZiepJlV3S0EyO34/view?usp=sharing)

> Click the badge above to watch the full desktop walkthrough covering user registration, login authentication, Sentiment Analysis, Named Entity Recognition (NER), and Emotion Detection.

| Login Screen |                     Dashboard                     | NER Output |
| :---: |:-------------------------------------------------:| :---: |
| ![Login](resources/screenshots/login.png) | ![Dashboard](resources/screenshots/dashboard.png) | ![NER](resources/screenshots/ner.png) |