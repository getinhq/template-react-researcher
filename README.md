# ReAct Loop Implementation

## Objective
The **ReAct (Reason + Act)** pattern is the foundation of modern autonomous AI Agents. Instead of just answering a question immediately, the LLM is prompted to "Think" out loud, decide on an "Action" (using a tool), read the "Observation" (the tool's output), and loop until it reaches a "Final Answer".

In this challenge, you will build the raw Python `while` loop that orchestrates this exact process. Don't use heavy frameworks like LangGraph yet—building it from scratch teaches you exactly how Agents work under the hood!

## Instructions
1. Open `react.py`.
2. Notice the mock `search_google()` tool and `execute_action()` helper are already provided.
3. Implement the `run_react_agent()` loop.
   - Start a loop that runs up to `max_steps`.
   - Call the `llm_generate(prompt)` callback to get the model's output (in our tests, this is a mock LLM).
   - Immediately append the model's output to the `prompt` string so it retains memory of what it just said.
   - Check if the output contains `"Final Answer: "`. If so, extract the text after it and `return` it!
   - Check if the output contains `"Action: "`. If so, extract the action string (e.g., `search_google('...')`), pass it to `execute_action()`, and append the resulting `"Observation: {result}\n"` to the `prompt`.
4. Run tests using `pytest` to verify your loop properly formats and injects Observations back to the LLM!

## Setup
```bash
pip install -r requirements.txt
```

## Running Tests
```bash
pytest test_react.py
```
