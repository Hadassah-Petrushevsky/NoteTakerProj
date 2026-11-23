"""This file is used for reading the enviroment variables"""

import os

from dotenv import load_dotenv

load_dotenv()

# Returning model provider
def get_model_provider() -> str:
    return os.getenv("MODEL_PROVIDER", "openai").lower()

# Returning Api Key
def get_openai_api_key() -> str:
    api_key = os.getenv("OPENAI_API_KEY")
    if not api_key:
        raise ValueError("OPENAI_API_KEY is missing in env. file")
    return api_key

# Returning Model
def get_openai_model() -> str:
    return os.getenv("OPENAI_MODEL", "llama3:latest")
