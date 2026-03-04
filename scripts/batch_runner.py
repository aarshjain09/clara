import os
from extractor import extract_account_data
from agent_generator import generate_agent_spec
from utils import *
import json


DATASET = "dataset/demo_calls"


def process_demo(file):

    account_id = file.replace(".txt", "")

    transcript = load_text(os.path.join(DATASET, file))

    memo = extract_account_data(transcript, account_id)

    agent = generate_agent_spec(memo, "v1")

    save_json(memo_path(account_id, "v1"), memo)

    save_json(agent_path(account_id, "v1"), agent)

    print(f"Generated v1 for {account_id}")


def run():

    files = os.listdir(DATASET)

    for f in files:

        if f.endswith(".txt"):
            process_demo(f)


if __name__ == "__main__":
    run()