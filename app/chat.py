from .api_client import create_chat_completion
from config.settings import SYSTEM_MESSAGE, MODEL_NAME
from logger import logger

conversation_history = [
    {"role": "system", "content": SYSTEM_MESSAGE}
]


def generate_response(user_query: str) -> str:
    logger.info("Generating one-shot chat response")
    chat_completion = create_chat_completion(
        messages=[
            {"role": "system", "content": SYSTEM_MESSAGE},
            {"role": "user", "content": user_query}
        ],
        model=MODEL_NAME
    )
    return chat_completion.choices[0].message.content


def generate_response_with_memory(user_query: str) -> str:
    logger.info("Generating chat response with memory")
    conversation_history.append({"role": "user", "content": user_query})
    chat_completion = create_chat_completion(
        messages=conversation_history,
        model=MODEL_NAME
    )
    ai_response = chat_completion.choices[0].message.content
    conversation_history.append({"role": "assistant", "content": ai_response})
    return ai_response
