import sys
from src.llm_client import chat


def main():
    """
    CLI entry point:
    - Accepts prompt text from the CLI arguments
    - Joins them into a single prompt string.
    - Calls the chat function and prints result
    """
    prompt = " ".join(sys.argv[1:]) or "Hello!"
    result = chat(prompt)
    print("LLM resposne:", result)


if __name__ == "__main__":
    main()
