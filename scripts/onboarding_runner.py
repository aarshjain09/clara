import os
from updater import apply_updates
from agent_generator import generate_agent_spec
from diff_generator import generate_diff
from utils import *


DATASET = "dataset/onboarding_calls"


def process_onboarding(file):

    account_id = file.replace(".txt", "")

    onboarding_text = load_text(os.path.join(DATASET, file))

    old_memo = load_json(memo_path(account_id, "v1"))

    new_memo = apply_updates(old_memo, onboarding_text)

    agent = generate_agent_spec(new_memo, "v2")

    save_json(memo_path(account_id, "v2"), new_memo)

    save_json(agent_path(account_id, "v2"), agent)

    diff = generate_diff(old_memo, new_memo)

    changelog = changelog_path(account_id)

    with open(changelog, "w", encoding="utf-8") as f:

        f.write("Version v1 -> v2\n\n")

        for c in diff:
            f.write(f"- {c['field']} updated\n")

    print(f"Generated v2 for {account_id}")


def run():

    files = os.listdir(DATASET)

    for f in files:

        if f.endswith(".txt"):
            process_onboarding(f)


if __name__ == "__main__":
    run()