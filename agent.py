# agent.py
import os
import openai
from memory import load_memory, save_memory
from tools import calculate, wiki_search
from dotenv import load_dotenv

load_dotenv()

OPENAI_API_KEY = os.getenv("GEMINI_API_KEY")
openai.api_key = OPENAI_API_KEY

memory = load_memory()

def call_gemini(prompt):
    try:
        response = openai.ChatCompletion.create(
            model="text-bison-001",
            messages=[{"role": "user", "content": prompt}],
            temperature=0.7
        )
        return response.choices[0].message.content
    except Exception as e:
        return f"Error calling Gemini API: {e}"

def agent(input_text):
    # Check memory
    if input_text in memory:
        return f"Memory recall: {memory[input_text]}"

    # Tool detection
    input_lower = input_text.lower()

    # Calculator tool
    if any(op in input_lower for op in ["+", "-", "*", "/", "**", "%"]):
        output = calculate(input_text)
    
    # Wikipedia tool
    elif input_lower.startswith("wiki "):
        query = input_text[5:]
        output = wiki_search(query)
    
    # Default: call Gemini LLM
    else:
        output = call_gemini(input_text)

    # Save response to memory
    memory[input_text] = output
    save_memory(memory)

    return output
