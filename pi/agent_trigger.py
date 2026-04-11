import requests
from config import PICOCLAW_API

def trigger_agent(agent, message):
    try:
        response = requests.post(
            PICOCLAW_API,
            json={
                "agent": agent,
                "content": message
            },
            timeout=5
        )
        print("Agent triggered:", response.status_code)
    except Exception as e:
        print("Agent trigger failed:", e)