from azure.identity import DefaultAzureCredential
from azure.ai.projects import AIProjectClient
from azure.ai.inference import ChatCompletionsClient
from azure.ai.inference.models import SystemMessage, UserMessage
from .config import Settings
from pathlib import Path


def get_clients():
    settings = Settings.load()
    cred = DefaultAzureCredential()
    # Authenticate once to the project
    project_client = AIProjectClient(
        endpoint=settings.project_endpoint, credential=cred
    )
    # Use inference client for chat completions
    inference_client = ChatCompletionsClient(
        endpoint=settings.model_endpoint,
        credential=cred,
        credential_scopes=["https://cognitiveservices.azure.com/.default"],
    )
    return settings, project_client, inference_client


def get_system_prompt(
    prompt_file: str = "systemPrompt/generalSentimentPrompt.md",
) -> str:
    """
    Reads the system-prompt text from the specified file and returns it.

    Args:
      prompt_file (str): Path to the prompt file (relative or absolute).

    Returns:
      str: The prompt text.

    Raises:
      FileNotFoundError: If the file does not exist.
      OSError: If there is an I/O error reading the file.
    """
    path = Path(prompt_file)
    if not path.is_file():
        raise FileNotFoundError(f"Prompt file not found: {path}")

    with path.open(mode="r", encoding="utf-8") as f:
        text = f.read()

    return text


def chat(prompt: str) -> str:
    """
    Send a chat completion request to the Azure AI Foundry model and return the assistant’s response.

    Args:
        prompt (str): The user input prompt to send to the model.

    Returns:
        str: The content of the assistant’s reply (first choice).

    Workflow:
        1. Call get_clients() to load configuration, create the Foundry project client and the inference client.
        2. Load the system prompt from a prompt file via get_system_prompt().
        3. Build the message list:
             - A SystemMessage containing the system-level instructions (from the prompt file).
             - A UserMessage containing the user's prompt text.
        4. Use the inference client’s `complete()` method to send the request to the model with:
             - `model=settings.model_name`
        5. Extract and return the `.choices[0].message.content` from the response (the main reply text).

    Notes:
        - The inference client endpoint must be correctly set to your model’s endpoint (see settings.model_endpoint).
        - The user must have appropriate permissions and credential scope for the inference endpoint (`credential_scopes=["https://cognitiveservices.azure.com/.default"]`).

    Raises:
        Various exceptions may propagate if:
          - Configuration is missing (via Settings.load())
          - Authentication fails (DefaultAzureCredential).
          - The inference request returns an error (via the SDK).
    """
    settings, _, inference = get_clients()
    # Send the prompt with the system instruction
    response = inference.complete(
        model=settings.model_name,
        messages=[
            SystemMessage(get_system_prompt()),
            UserMessage(prompt),
        ],
    )
    # Return the assistant’s text content
    return response.choices[0].message.content
