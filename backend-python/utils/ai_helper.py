import os
from openai import OpenAI

api_key = os.getenv('OPENAI_API_KEY')
if api_key:
    client = OpenAI(api_key=api_key)
else:
    client = None

def summarize_text(text):
    if client:
        try:
            response = client.chat.completions.create(
                model="gpt-3.5-turbo",
                messages=[
                    {"role": "system", "content": "Summarize the following text in a few sentences."},
                    {"role": "user", "content": text}
                ],
                max_tokens=100
            )
            return response.choices[0].message.content.strip()
        except Exception as e:
            return f"Error summarizing: {str(e)}"
    else:
        return "Summarized text goes here."

def extract_keywords(text):
    if client:
        try:
            response = client.chat.completions.create(
                model="gpt-3.5-turbo",
                messages=[
                    {"role": "system", "content": "Extract the main keywords from the following text. Return as a comma-separated list."},
                    {"role": "user", "content": text}
                ],
                max_tokens=50
            )
            keywords = response.choices[0].message.content.strip().split(',')
            return [kw.strip() for kw in keywords]
        except Exception as e:
            return [f"Error extracting keywords: {str(e)}"]
    else:
        return ["keyword1", "keyword2", "keyword3"]