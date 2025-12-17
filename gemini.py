import google.generativeai as genai
from dotenv import load_dotenv
import os

load_dotenv()

genai.configure(api_key=os.getenv("AIzaSyDX50NDebRfHQSoWsSsbvV2a6XrXaeTeyo"))

def generate_response(prompt: str, model: str):
    model_instance = genai.GenerativeModel(model)
    response = model_instance.generate_content(prompt)
    return response.text
