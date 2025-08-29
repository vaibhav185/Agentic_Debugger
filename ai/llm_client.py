# import openai
# from config import OPENAI_API_KEY, LLM_MODEL

# openai.api_key = OPENAI_API_KEY

# def query_llm(prompt: str) -> str:
#     """Send prompt to LLM and return completion."""
#     resp = openai.ChatCompletion.create(
#         model=LLM_MODEL,
#         messages=[{"role": "user", "content": prompt}],
#         temperature=0
#     )
#     return resp.choices[0].message.content.strip()


from putergenai import PuterClient
from config import PUTER_TOKEN, LLM_MODEL   # store your token + model in config.py

# Initialize client with token (safer than username/password)
client = PuterClient(token=PUTER_TOKEN)

def query_llm(prompt: str) -> str:
    """Send prompt to LLM via Puter and return completion."""
    resp = client.ai_chat(
        messages=[{"role": "user", "content": prompt}],
        options={
            "model": LLM_MODEL,
            # For some models (like gpt-5-nano), temperature must be 1
            # For gpt-4o or gpt-4o-mini, you can set temperature
            "temperature": 0.7
        }
    )
    return resp["response"]["result"]["message"]["content"].strip()
