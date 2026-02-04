import os
import google.generativeai as genai
from dotenv import load_dotenv

load_dotenv()

genai.configure(api_key=os.getenv("GEMINI_API_KEY"))

model = genai.GenerativeModel("models/gemini-1.5-flash")

def call_llm(system_prompt, messages):
    try:
        prompt = system_prompt + "\n\n"
        for msg in messages:
            prompt += f"{msg['role']}: {msg['content']}\n"

        response = model.generate_content(prompt)

        if not response or not response.text:
            return "Okay, can you explain more?"

        return response.text.strip()

    except Exception as e:
        print("LLM ERROR:", e)
        return "Hmm, I’m not sure I understood that. Can you clarify?"
