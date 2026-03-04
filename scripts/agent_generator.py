def generate_agent_spec(memo, version):

    company = memo["company_name"]

    system_prompt = f"""
You are the phone assistant for {company}.

Business Hours Flow:
1. Greet caller politely
2. Ask how you can help
3. Collect caller name and phone
4. Determine request
5. Route call appropriately
6. Confirm next steps
7. Ask if anything else is needed
8. Close the call politely

After Hours Flow:
1. Greet caller
2. Ask if this is an emergency
3. If emergency collect:
   - name
   - phone number
   - address
4. Attempt call transfer
5. If transfer fails reassure caller and promise quick follow-up

Emergency triggers:
{memo["emergency_definition"]}

Call Transfer Protocol:
- Try transfer
- Wait 30 seconds
- Retry twice
- If failed inform caller someone will follow up soon
"""

    return {
        "agent_name": f"{company} Virtual Assistant",
        "voice_style": "friendly-professional",
        "version": version,
        "system_prompt": system_prompt,
        "variables": {
            "business_hours": memo["business_hours"],
            "office_address": memo["office_address"],
            "services_supported": memo["services_supported"]
        },
        "tool_placeholders": [],
        "call_transfer_protocol": memo["call_transfer_rules"]
    }