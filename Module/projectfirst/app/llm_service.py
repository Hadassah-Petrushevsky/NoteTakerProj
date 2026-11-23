"""Connection"""

from openai import OpenAI

from app.config import (
    get_openai_model,
    get_openai_api_key,
    get_model_provider,
)

def get_client_and_model():
    # Fetching information
    provider = get_model_provider()

    if provider == "openai":
        client = OpenAI(base_url="http://localhost:11434/v1", api_key=get_openai_api_key()) # Extracting client
        model = get_openai_model()
        return client, model, provider


    raise ValueError(
        "Unsupported MODEL_PROVIDER. Use 'openai'"
    )

# Call LLM
def call_llm(system_prompt: str, user_prompt: str, temperature: float = 0.1) -> str:
    client, model, provider = get_client_and_model()

    print(f"Using {provider} model: {model}")

    #invoke LLM
    response = client.chat.completions.create(
        model=model,
        messages = [
            {
                "role" : "system",
                "content" : system_prompt,
            },
            {
                "role" : "user",
                "content" : user_prompt,
            },
        ],
        temperature=temperature, # Pause temperature
    )

    # token used (possibly deletion worthy)
    if response.usage:
        print("\n ==== TOKEN USAGE ==== \n ")
        print(f"Prompt tokens: {response.usage.prompt_tokens}")
        print(f"Completion tokens: {response.usage.completion_tokens}")
        print(f"Total tokens: {response.usage.total_tokens}")

    return response.choices[0].message.content