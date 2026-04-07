import os
from dotenv import load_dotenv

load_dotenv()

SYSTEM_MESSAGE = (
    "You are a helpful math assistant with capabilities to make math easier to understand. "
    "Assume you are teaching someone with minimal exposure to concepts they want to discuss."
)
MODEL_NAME = os.environ.get("GROQ_MODEL", "groq/compound")
