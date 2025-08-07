import requests

def search_knowledge(query):
    url = "http://10.4.31.18:8001/v1/chat/completions"
    payload = {
        "groupId": "AI_INDUSTRY_2025",
        "content": query,
        "limit": 5,
        "similarity": 0.45
    }
    try:
        res = requests.post(url, json=payload, timeout=10)
        return res.json().get("data", [])
    except Exception as e:
        return {"error": str(e)}
