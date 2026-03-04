def apply_updates(memo, onboarding_text):

    text = onboarding_text.lower()

    if "gas leak" in text:
        if "gas leak" not in memo["emergency_definition"]:
            memo["emergency_definition"].append("gas leak")

    if "24/7" in text or "24 hours" in text:
        memo["business_hours"] = {
            "days": "all",
            "start": "00:00",
            "end": "23:59",
            "timezone": ""
        }

    if "after hours transfer" in text:
        memo["emergency_routing_rules"].append(
            "transfer to technician after hours"
        )

    return memo