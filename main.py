# main.py
from agent import agent

print("Welcome to Gemini LLM Agent. Type 'exit' to quit.")

while True:
    user_input = input("You: ")
    if user_input.lower() == "exit":
        break
    response = agent(user_input)
    print("Agent:", response)
