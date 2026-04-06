import os
from dotenv import load_dotenv
from pathlib import Path
from google import genai

load_dotenv(Path("C:/Users/Bharat group/OneDrive/Desktop/Fake-news-detection-project/.env"))
client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))

def ai_analysis(news_text):
    response = client.models.generate_content(
        model="gemini-2.5-flash",
        contents=f"""Analyze this news briefly.

            Give answer in short clean paragraphs.
            No markdown symbols.
            No stars.
            No bullet overload.

            News:
            {news_text[:300]}"""
    )
    return response.text
