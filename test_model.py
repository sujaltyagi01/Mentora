from agents import llm

print("Testing Gemini...")

try:
    response = llm.invoke("Say hello in one sentence.")

    print("Gemini working!")
    print(response.text)

except Exception as e:
    print("Gemini ERROR:", repr(e))