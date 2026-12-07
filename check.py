import os, time
from dotenv import load_dotenv
from langchain_google_genai import ChatGoogleGenerativeAI

load_dotenv()

llm = ChatGoogleGenerativeAI(
    model="gemini-3.5-flash-lite",
    google_api_key=os.getenv("GEMINI_API_KEY"),
    timeout=60,
    max_retries=1,   # one attempt, so errors show quickly
)

print("Calling Gemini...", flush=True)
start = time.time()

try:
    print(llm.invoke("Say hello in one sentence.").text)
except Exception as e:
    print("ERROR:", repr(e))

print(f"Took {time.time() - start:.1f} seconds")