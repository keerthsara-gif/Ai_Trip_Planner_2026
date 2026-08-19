"""Entry point for the LangChain Trip Planner agent.
Usage:
  python main.py --prompt "Plan a 3-day trip to Paris for two adults"
"""
import argparse
import sys

from agent import create_agent, plan_trip


def parse_args():
    p = argparse.ArgumentParser(description="LangChain Trip Planner agent CLI")
    p.add_argument("--prompt", required=True, help="Natural language prompt describing the trip to plan")
    return p.parse_args()


def main():
    args = parse_args()
    try:
        agent = create_agent()
    except Exception as e:
        print(f"Failed to create agent: {e}", file=sys.stderr)
        sys.exit(2)

    try:
        result = plan_trip(agent, args.prompt)
        print("\n=== Agent output ===\n")
        print(result)
    except Exception as e:
        print(f"Agent run failed: {e}", file=sys.stderr)
        sys.exit(3)


if __name__ == "__main__":
    main()
