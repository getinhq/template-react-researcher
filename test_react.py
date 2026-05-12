import pytest
import re
from react import run_react_agent

class MockLLM:
    def __init__(self):
        self.call_count = 0

    def generate(self, prompt: str) -> str:
        self.call_count += 1
        
        # State 1: The agent decides to search
        if self.call_count == 1:
            return "Thought: I need to find out about the SpaceX launch.\nAction: search_google('SpaceX latest launch')"
            
        # State 2: The agent sees the observation and provides the final answer
        elif self.call_count == 2:
            assert "Observation: SpaceX successfully launched" in prompt, "The observation result was not properly appended to the prompt!"
            return "Thought: The observation says the CEO is Elon Musk.\nFinal Answer: Elon Musk"
            
        return "Final Answer: Error - Loop ran too many times"

def test_react_loop():
    mock_llm = MockLLM()
    
    # Inject our mock LLM into the student's orchestration loop
    final_answer = run_react_agent(
        query="Who is the CEO of the company that built the latest rocket?",
        llm_generate=mock_llm.generate
    )
    
    # Assert the loop correctly parsed and returned the final answer string
    assert "Elon Musk" in final_answer, f"Expected 'Elon Musk', got '{final_answer}'"
    
    # Assert the loop properly stopped after finding the final answer (exactly 2 iterations)
    assert mock_llm.call_count == 2, f"The loop should have iterated exactly twice, but ran {mock_llm.call_count} times"
