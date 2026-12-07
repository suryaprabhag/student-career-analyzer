from langchain_groq import ChatGroq

from config.settings import GROQ_API_KEY, GROQ_MODEL


def get_chat_model() -> ChatGroq:
    if not GROQ_API_KEY or GROQ_API_KEY == "your_actual_groq_key":
        raise ValueError("Set GROQ_API_KEY in your .env file.")

    return ChatGroq(
        model=GROQ_MODEL,
        api_key=GROQ_API_KEY,
        temperature=0,
        timeout=60,
        max_retries=1,
    )