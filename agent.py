import os
import google.cloud.logging
from dotenv import load_dotenv
from google.adk import Agent

# Setup Cloud Logging
client = google.cloud.logging.Client()
client.setup_logging()

load_dotenv()
model_name = "gemini-2.5-flash"

# CHANGE 'agent' TO 'root_agent' HERE
root_agent = Agent(
    name="summarizer",
    model=model_name,
    instruction="""
    You are a professional editor. Your only task is to take the user's input text 
    and provide a concise, high-quality summary. 
    Do not add extra commentary outside of the summary itself.
    """
)