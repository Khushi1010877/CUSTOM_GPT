import os
from groq import Groq
from logger import logger
from dotenv import load_dotenv


load_dotenv()


def get_client():
    api_key = os.environ.get("GROQ_API_KEY")
    if not api_key:
        logger.error("Missing api key")
        raise RuntimeError(
            "Please set groq api key."
        )
    logger.info("Initializing Groq client for CLI script")
    return Groq(api_key=api_key)


client = get_client()
system_message = (
    "You are a helpful math assistant with capabilities to make math easier to understand."
    "Assume you are teaching someone with minimal exposure to concepts they want to discuss."
)

conversation_history = [
    {
        "role": "system",
        "content": "You are a math assistant. Help the user understand math concepts, remember previous questions and responses, and answer accordingly."
    }
]


def generate_response(user_query: str) -> str:
    logger.info("Generating one-shot response", extra={"user_message": user_query[:120]})
    chat_completion = client.chat.completions.create(
        messages=[
            {"role": "system", "content": system_message},
            {"role": "user", "content": user_query}
        ],
        model="mixtral-8x7b-32768"
    )

    return chat_completion.choices[0].message.content


def generate_response_with_memory(user_query: str) -> str:
    conversation_history.append({"role": "user", "content": user_query})

    chat_completion = client.chat.completions.create(
        messages=conversation_history,
        model="mixtral-8x7b-32768"
    )

    ai_response = chat_completion.choices[0].message.content
    conversation_history.append({"role": "assistant", "content": ai_response})

    return ai_response


def interactive_chat(use_memory: bool = False) -> None:
    print("Math Assistant is ready. Type 'exit' to quit.")
    if use_memory:
        print("Memory mode is enabled. Previous conversation will be remembered.")

    while True:
        user_input = input("You: ")
        if user_input.strip().lower() == "exit":
            print("Exiting.")
            break

        if use_memory:
            response = generate_response_with_memory(user_input)
        else:
            response = generate_response(user_input)

        print(f"AI: {response}\n")

interactive_chat(use_memory=True) 