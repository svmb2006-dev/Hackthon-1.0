import os
from openai import OpenAI
import sqlite3

class TextController:
    def __init__(self):
        api_key = os.getenv('OPENAI_API_KEY')
        if api_key:
            self.client = OpenAI(api_key=api_key)
        else:
            self.client = None

    def simplify_text(self, text, profile=None):
        if not text:
            return "No text provided."
        if profile is None:
            profile = {'dyslexia': False, 'adhd': False}
        if self.client:
            try:
                system_prompt = "Simplify the following text."
                if profile['dyslexia']:
                    system_prompt += " For dyslexia: use short words, clear sentences, avoid complex structures."
                if profile['adhd']:
                    system_prompt += " For ADHD: keep it concise, highlight key points, use bullet points if appropriate."
                response = self.client.chat.completions.create(
                    model="gpt-3.5-turbo",
                    messages=[
                        {"role": "system", "content": system_prompt},
                        {"role": "user", "content": text}
                    ],
                    max_tokens=200
                )
                return response.choices[0].message.content.strip()
            except Exception as e:
                return f"Error simplifying text: {str(e)}"
        else:
            # Fallback
            words = text.split()[:10]
            return ' '.join(words) + '...' if len(words) == 10 else ' '.join(words)