"""LangChain Trip Planner Agent scaffold
Contains: create_agent() and plan_trip() entrypoints.
Replace tool implementations with real API calls as needed.
"""
from dotenv import load_dotenv
import os
from typing import Any

# Import LangChain pieces. Keep imports local to avoid import-time errors when deps missing.
try:
    from langchain import OpenAI
    from langchain.agents import initialize_agent, Tool, AgentType
except Exception:
    # Provide helpful error if dependencies are missing at runtime
    OpenAI = None
    initialize_agent = None
    Tool = None
    AgentType = None


def maps_tool(query: str) -> str:
    """Placeholder for a maps search tool. Replace with real API integration."""
    return f"[maps_tool placeholder] Would search maps for: {query}"


def booking_tool(details: str) -> str:
    """Placeholder for a booking tool. Replace with real API integration."""
    return f"[booking_tool placeholder] Would check booking for: {details}"


def create_agent() -> Any:
    """Create and return a LangChain agent instance.
    Raises RuntimeError if required deps or env vars are missing.
    """
    load_dotenv()
    api_key = os.getenv("OPENAI_API_KEY")
    if not api_key:
        raise RuntimeError("OPENAI_API_KEY not set. Copy .env.example to .env and fill it.")

    if OpenAI is None or initialize_agent is None:
        raise RuntimeError("Missing langchain/openai packages. Run: pip install -r requirements.txt")

    llm = OpenAI(openai_api_key=api_key, temperature=0.2)

    tools = [
        Tool(name="maps", func=maps_tool, description="Get maps and location info"),
        Tool(name="booking", func=booking_tool, description="Check availability and make bookings"),
    ]

    agent = initialize_agent(tools, llm, agent=AgentType.ZERO_SHOT_REACT_DESCRIPTION, verbose=True)
    return agent


def plan_trip(agent: Any, prompt: str) -> str:
    """Run the agent on a planning prompt and return the result."""
    return agent.run(prompt)
