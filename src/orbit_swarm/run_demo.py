import argparse
import json
from datetime import datetime, timezone
from pathlib import Path

from .agents import default_agents


def run(task: str) -> dict:
    results = [agent.run(task) for agent in default_agents()]
    return {
        "task": task,
        "created_at": datetime.now(timezone.utc).isoformat(),
        "agents": results,
        "summary": {
            "recommended_next_step": "Run the same task with live MiMo API and compare output quality.",
            "evaluation_dimensions": [
                "reasoning quality",
                "latency",
                "instruction following",
                "debugging usefulness",
                "deployment practicality",
            ],
        },
    }


def main() -> None:
    parser = argparse.ArgumentParser(description="Run a local MiMo Orbit Swarm simulation")
    parser.add_argument("--task", required=True)
    parser.add_argument("--out", default="runs/latest.json")
    args = parser.parse_args()

    result = run(args.task)
    out = Path(args.out)
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(json.dumps(result, indent=2), encoding="utf-8")
    print(json.dumps(result, indent=2))
    print(f"\nSaved: {out}")


if __name__ == "__main__":
    main()
