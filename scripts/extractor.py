import re


def extract_account_data(text, account_id):

    data = {
        "account_id": account_id,
        "company_name": "",
        "business_hours": {
            "days": "",
            "start": "",
            "end": "",
            "timezone": ""
        },
        "office_address": "",
        "services_supported": [],
        "emergency_definition": [],
        "emergency_routing_rules": [],
        "non_emergency_routing_rules": [],
        "call_transfer_rules": {
            "timeout": 30,
            "retries": 2
        },
        "integration_constraints": [],
        "after_hours_flow_summary": "",
        "office_hours_flow_summary": "",
        "questions_or_unknowns": [],
        "notes": ""
    }

    lines = text.split("\n")

    for line in lines:

        l = line.lower()

        if "company" in l:
            data["company_name"] = line.split(":")[-1].strip()

        if "address" in l:
            data["office_address"] = line.split(":")[-1].strip()

        if "service" in l:
            data["services_supported"].append(line.strip())

        if "emergency" in l:
            data["emergency_definition"].append(line.strip())

        if "transfer" in l:
            data["emergency_routing_rules"].append(line.strip())

        if "hours" in l or "open" in l:
            hours = re.findall(r"\d{1,2}\s*(am|pm)", l)
            if len(hours) >= 2:
                data["business_hours"]["start"] = hours[0]
                data["business_hours"]["end"] = hours[1]

    return data