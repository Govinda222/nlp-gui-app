import os
from groq import Groq
from dotenv import load_dotenv

load_dotenv()


class API:
    def __init__(self):
        self.client = Groq(api_key=os.environ.get("GROQ_API_KEY"))
        self.model = "openai/gpt-oss-20b"

    def _query(self, system_prompt, user_text):
        chat_completion = self.client.chat.completions.create(
            messages=[
                {"role": "system", "content": system_prompt},
                {"role": "user", "content": user_text},
            ],
            model=self.model,
            temperature=0.2,
        )
        return chat_completion.choices[0].message.content.strip()

    def sentiment_analysis(self, text):
        prompt = (
            "You are a concise NLP Sentiment Analyzer. Classify the text's sentiment as "
            "Positive, Negative, or Neutral, give a confidence percentage, and provide a "
            "1-sentence explanation. Format cleanly in plain text."
        )
        return self._query(prompt, text)

    def ner(self, text):
        prompt = (
            "You are a Named Entity Recognition (NER) engine. Extract all named entities "
            "(Person, Organization, Location, Date, Product, etc.) from the text. "
            "List each as 'Entity -> Category' on a new line. If none exist, state 'No named entities found.'"
        )
        return self._query(prompt, text)

    def emotion_prediction(self, text):
        prompt = (
            "You are an Emotion Detection engine. Identify the primary emotion(s) in the text "
            "(e.g., Joy, Sadness, Anger, Fear, Surprise, Disgust, Neutral) with approximate percentages "
            "and a brief 1-sentence reason. Format cleanly in plain text."
        )
        return self._query(prompt, text)