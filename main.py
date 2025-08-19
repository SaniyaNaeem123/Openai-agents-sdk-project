from agents import Agent, Runner
import os
from dotenv import load_dotenv
import google.generativeai as genai

load_dotenv()


genai.configure(api_key=os.getenv("GEMINI_API_KEY"))


greeting_agent = Agent(
    name="Greeting Agent",
    instructions="You are a greeting agent, your task is say salam, when someone says hello, hi, or anything similar.",
    model="gemini-2.0-flash",
)


input_value = input("Enter a prompt/question: " )

agent_result = Runner.run_sync(greeting_agent, input_value)

print(agent_result.final_output)