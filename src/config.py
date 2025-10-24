import os
from dataclasses import dataclass
from dotenv import load_dotenv

load_dotenv()


@dataclass(frozen=True)
class Settings:
    """
    Settings is a simple configuration class that holds the key environment values
    your project needs in order to connect to your Azure AI Foundry endpoint and model.

    What this file does:
      - Loads environment variables (via python-dotenv) from a `.env` file (if present) or from the OS environment.
      - Defines a dataclass `Settings` that encapsulates the required settings (endpoint, model name).
      - Validates that the required variables are present (throws RuntimeError if missing).
      - Offers a static method `.load()` to build the Settings object.

    What the user needs to do:
      1. Copy `.env.example` to `.env` in your project root.
      2. In `.env`, set:
         - `PROJECT_ENDPOINT` to your Foundry project endpoint URL (e.g., `https://your-foundry.services.ai.azure.com/api/projects/your-project`).
         - `MODEL_DEPLOYMENT_NAME` to the name of the model deployment you created (“Models + endpoints” tab).
         - `MODEL_ENDPOINT` to your model endpoint URL (e.g., `https://your-model.inference.ai.azure.com/v1/chat/completions`).
      3. Ensure you’ve logged in / configured Entra ID credentials (e.g., via `az login` or service principal).
      4. Then your code can call `Settings.load()` and it will pick up those values and fail early if missing.

    Explain what it means that it’s frozen:
      By declaring `@dataclass(frozen=True)`, we make instances of `Settings` immutable:
         - After `Settings.load()` returns an object, you cannot modify any of its attributes.
         - This helps maintain configuration integrity (you don’t accidentally change it at runtime).
      Immutability is good for configuration objects because they represent “once-set up” values that shouldn’t change.

    Explain how to use it:
      - In your main code, you call:
        ```python
        settings = Settings.load()
        ```
      - Then you access `settings.project_endpoint` or `settings.model_name` wherever needed.
      - Because it’s `frozen`, you know your config stays constant for that run.

    Explain how to set both of these using the CLI for PowerShell and Bash:
      - **PowerShell**:
        ```powershell
        $Env:PROJECT_ENDPOINT = "https://your-foundry.services.ai.azure.com/api/projects/your-project"
        $Env:MODEL_DEPLOYMENT_NAME = "myModelDeployment"
        # Optionally: az login
        ```
      - **Bash** (Linux/macOS):
        ```bash
        export PROJECT_ENDPOINT="https://your-foundry.services.ai.azure.com/api/projects/your-project"
        export MODEL_DEPLOYMENT_NAME="myModelDeployment"
        export MODEL_ENDPOINT="yourModelEndpoint"
        # Optionally: az login
        ```
      - After setting those env vars, you run your Python script or notebook and `config.py` will pick them up.

    """

    project_endpoint: str
    model_endpoint: str
    model_name: str

    @staticmethod
    def load() -> "Settings":
        pe = os.getenv("PROJECT_ENDPOINT")
        me = os.getenv("MODEL_ENDPOINT")
        mn = os.getenv("MODEL_DEPLOYMENT_NAME")
        if not pe or not mn or not me:
            raise RuntimeError(
                "Missing PROJECT_ENDPOINT or MODEL_DEPLOYMENT_NAME OR MODEL_ENDPOINT in env"
            )
        return Settings(project_endpoint=pe, model_name=mn, model_endpoint=me)
