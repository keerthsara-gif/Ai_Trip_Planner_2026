LangChain Trip Planner Agent

This scaffold provides a starting point for an autonomous AI Trip Planner built with LangChain and OpenAI.

Quick start
1. python -m venv .venv
2. .\.venv\Scripts\Activate (Windows PowerShell) or .venv\Scripts\activate
3. pip install -r requirements.txt
4. copy .env.example to .env and set OPENAI_API_KEY
5. python main.py --prompt "Plan a 5-day trip to Kyoto for a family with two kids"

Files
- main.py: CLI entrypoint
- agent.py: LangChain agent creation and tool placeholders
- requirements.txt: Python deps
- .env.example: example environment variables

Notes
- Tools (maps, booking) are placeholders. Replace the tool implementations in agents/tools with real API calls.
- This scaffold intentionally keeps implementations minimal so its easy to extend.
