import argparse
import json
import os
import urllib.error
import urllib.request


def chat(prompt: str) -> dict:
    api_key = os.getenv("MIMO_API_KEY")
    if not api_key:
        raise SystemExit("Set MIMO_API_KEY first")

    base_url = os.getenv("MIMO_BASE_URL", "https://platform.xiaomimimo.com/v1").rstrip("/")
    model = os.getenv("MIMO_MODEL", "mimo-v2.5")

    payload = {
        "model": model,
        "messages": [
            {"role": "system", "content": "You are a senior AI agent engineer."},
            {"role": "user", "content": prompt},
        ],
        "temperature": 0.2,
    }

    req = urllib.request.Request(
        f"{base_url}/chat/completions",
        data=json.dumps(payload).encode("utf-8"),
        headers={
            "Authorization": f"Bearer {api_key}",
            "Content-Type": "application/json",
        },
        method="POST",
    )
    try:
        with urllib.request.urlopen(req, timeout=120) as resp:
            return json.loads(resp.read().decode("utf-8"))
    except urllib.error.HTTPError as exc:
        body = exc.read().decode("utf-8", errors="replace")
        raise SystemExit(f"HTTP {exc.code}: {body}")


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--prompt", required=True)
    args = parser.parse_args()
    print(json.dumps(chat(args.prompt), indent=2, ensure_ascii=False))


if __name__ == "__main__":
    main()
