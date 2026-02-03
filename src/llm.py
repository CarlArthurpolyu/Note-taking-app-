# import libraries
import os
from dotenv import load_dotenv
from openai import OpenAI
#[Add your code here]

load_dotenv() # Loads environment variables from .env
token = os.environ["GITHUB_TOKEN"]
endpoint = "https://models.github.ai/inference"
model = "openai/gpt-4.1-mini"
# A function to call an LLM model and return the response
def call_llm_model(model, messages, temperature=1.0, top_p=1.0):
    client = OpenAI(base_url=endpoint,api_key=token)
    response = client.chat.completions.create(
        messages=messages,
        temperature=temperature, top_p=top_p, model=model)
    return response.choices[0].message.content
# A function to translate text to a target language
def translate_text(text, target_language, model=model, temperature=1.0, top_p=1.0):
    messages = [
        {"role": "system", "content": f"You are a translation assistant. Translate the following text to {target_language}. Only return the translated text."},
        {"role": "user", "content": text}
    ]
    return call_llm_model(model, messages, temperature=temperature, top_p=top_p)
# Run the main function if this script is executed
#[Add your code here]