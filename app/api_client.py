import os
from groq import Groq
from logger import logger


def get_client() -> Groq:
    api_key = os.environ.get("GROQ_API_KEY")
    if not api_key:
        logger.error("Missing GROQ_API_KEY environment variable")
        raise RuntimeError(
            "Please set the GROQ_API_KEY environment variable before using the Groq client."
        )
    logger.info("Initializing Groq client")
    return Groq(api_key=api_key)


def create_chat_completion(messages, model):
    client = get_client()
    return client.chat.completions.create(messages=messages, model=model)
