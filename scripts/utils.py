import os
import json
from datetime import datetime

# Get project root directory
PROJECT_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

BASE_OUTPUT = os.path.join(PROJECT_ROOT, "outputs", "accounts")
CHANGELOG_DIR = os.path.join(PROJECT_ROOT, "changelog")

def ensure_dir(path):
    os.makedirs(path, exist_ok=True)

def load_text(path):
    with open(path, "r", encoding="utf-8") as f:
        return f.read()


def save_json(path, data):
    ensure_dir(os.path.dirname(path))
    with open(path, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=2)


def load_json(path):
    with open(path, "r", encoding="utf-8") as f:
        return json.load(f)


def account_path(account_id, version):
    return os.path.join(BASE_OUTPUT, account_id, version)


def memo_path(account_id, version):
    return os.path.join(account_path(account_id, version), "memo.json")


def agent_path(account_id, version):
    return os.path.join(account_path(account_id, version), "agent_spec.json")


def changelog_path(account_id):
    ensure_dir(CHANGELOG_DIR)
    return os.path.join(CHANGELOG_DIR, f"{account_id}.md")


def timestamp():
    return datetime.utcnow().isoformat()