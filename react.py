import re
from typing import Callable

def search_google(query: str) -> str:
    # A mock search engine for the challenge
    if "SpaceX" in query:
        return "SpaceX successfully launched Starship yesterday. The CEO is Elon Musk."
    return "No results found."

def execute_action(action_string: str) -> str:
    """
    Parses a string like `search_google('SpaceX latest launch')`
    Executes the function and returns the string result.
    """
    if action_string.startswith("search_google"):
        # Extract the query inside the quotes
        match = re.search(r"search_google\(['\"](.*?)['\"]\)", action_string)
        if match:
            return search_google(match.group(1))
    return "Error: Unknown action"

def run_react_agent(query: str, llm_generate: Callable[[str], str], max_steps: int = 5) -> str:
    """
    Implements the ReAct (Reason + Act) orchestration loop.
    
    1. Initialize the `prompt` with the system instructions and the user `query`.
    2. Loop up to `max_steps` times.
    3. Call `llm_generate(prompt)` to get the model's response.
    4. Append the model's response to the `prompt`.
    5. Check if the response contains "Final Answer: ". If so, extract the text and return it.
    6. Check if the response contains "Action: ". If so:
       - Extract the action string.
       - Call `execute_action()`.
       - Append "Observation: {result}\n" to the `prompt`.
    7. Repeat until the Final Answer is reached.
    """
    prompt = f"System: You have access to search_google(query). Format: Thought -> Action -> Observation.\nUser: {query}\n"
    
    # TODO: Implement the ReAct Loop
    pass
