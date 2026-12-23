

"""%%writefile day-03/call_llm.py
# day-03/call_llm.py  - run:  python day-03/call_llm.py
# Calling an LLM API the safe way: the key comes from an environment variable, a timeout, retries, and an offline stub
# so your code still runs without a key. Works with any chat API that takes {"model", "messages"} (many free tiers do).
import os, time, json
import requests

URL = os.environ.get("LLM_API_URL", "")       # for example the chat completions URL of your provider
KEY = os.environ.get("LLM_API_KEY", "")       # never write the key in code or commit it
MODEL = os.environ.get("LLM_MODEL", "")

def offline_stub(messages):
    q = messages[-1]["content"]
    return f"[offline stub] I would answer: '{q[:40]}'. Set LLM_API_URL, LLM_API_KEY and LLM_MODEL to use a real model."

def ask(question, system="You are a helpful college help desk. Answer in one line.", tries=3):
    messages = [{"role": "system", "content": system}, {"role": "user", "content": question}]
    if not (URL and KEY and MODEL):
        return offline_stub(messages), "stub"
    for i in range(tries):
        try:
            r = requests.post(URL, headers={"Authorization": f"Bearer {KEY}"}, json={"model": MODEL, "messages": messages, "max_tokens": 200}, timeout=20)
            if r.status_code == 429 or r.status_code >= 500:
                time.sleep(2 ** i); continue          # busy: wait 1 s, 2 s, 4 s
            r.raise_for_status()
            return r.json()["choices"][0]["message"]["content"], "api"
        except requests.RequestException as e:
            last = str(e); time.sleep(2 ** i)
    return "Sorry, the AI is busy. Please try again.", "failed"

answer, how = ask("What is the late fee?")
print("Mode:", how)
print("Answer:", answer)
print("Key read from the environment:", "yes" if KEY else "no key set (that is fine for today)")
"""


# day-03/call_llm.py

# 1. IMPORTING LIBRARIES

import os
import requests
import time

# 2. READING ENVIRONMENT VARIABLES

URL = os.environ.get(
    "LLM_API_URL",
    "https://generativelanguage.googleapis.com/v1beta/openai/chat/completions"
)

KEY = os.environ.get("LLM_API_KEY", "")
MODEL = os.environ.get("LLM_MODEL", "gemini-3.8-flash")


# 3. OFFLINE FALLBACK

def offline_stub(messages):
    q = messages[-1]["content"]
    return f"[offline stub] I would answer: '{q[:40]}'."


# 4. MAIN LLM FUNCTION

def ask(
    question,
    system="You are a helpful college help desk. Answer in one line.",
    tries=3
):

    messages = [
        {"role": "system", "content": system},
        {"role": "user", "content": question}
    ]

    # Check whether API key exists
    if not KEY:
        return offline_stub(messages), "stub"

    # Attempt API request
    for i in range(tries):

        try:
            r = requests.post(
                URL,
                headers={
                    "Authorization": f"Bearer {KEY}"
                },
                json={
                    "model": MODEL,
                    "messages": messages,
                    "max_tokens": 200
                },
                timeout=20
            )

            # Handle payment errors
            if r.status_code == 402:
                return "Payment required.", "billing_error"

            # Handle rate limits
            if r.status_code == 429:
                print("Rate limit reached. Retrying...")
                time.sleep(2 ** i)
                continue

            # Handle server errors
            if r.status_code >= 500:
                print("Provider server error. Retrying...")
                time.sleep(2 ** i)
                continue

            # Detect other HTTP errors
            r.raise_for_status()

            # Extract response
            answer = r.json()["choices"][0]["message"]["content"]

            return answer, "api"

        except requests.RequestException as e:

            print(f"Attempt {i + 1} failed: {e}")

            if e.response is not None:
                print("Status:", e.response.status_code)
                print("Response:", e.response.text)

            # Wait before another attempt
            if i < tries - 1:
                time.sleep(2 ** i)

    return "Sorry, the AI is unavailable. Please try again.", "failed"


# 5. TEST THE MODEL

answer, how = ask("What is the late fee?")

print("Provider: Gemini")
print("Model:", MODEL)
print("Mode:", how)
print("Answer:", answer)
print("API key configured:", "yes" if KEY else "no")
