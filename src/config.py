"""Minimal .env loader (stdlib only). Existing environment variables win."""
import os

ENV_PATH = os.path.join(os.path.dirname(__file__), "..", ".env")


def load_env(path: str = ENV_PATH):
    if not os.path.exists(path):
        return
    with open(path, encoding="utf-8-sig") as f:
        for line in f:
            line = line.strip()
            if not line or line.startswith("#") or "=" not in line:
                continue
            key, _, value = line.partition("=")
            os.environ.setdefault(key.strip(), value.strip())
