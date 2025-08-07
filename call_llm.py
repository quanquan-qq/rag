import requests

API_URL = "http://10.4.31.223:9001/v1/chat/completions"
TOKEN = "clamc2024GPTPN72"

def extract_info_from_paragraph(paragraph):
    prompt = f"""请提取以下内容：
1. 涉及公司名称
2. 行业标签
3. 摘要（不超过100字）
4. 明确的投资建议结论
内容如下：
{paragraph}"""

    payload = {
        "messages": [{"role": "user", "content": prompt}],
        "model": "gpt-3.5-turbo",
        "max_completion_tokens": 512
    }
    headers = {
        "Content-Type": "application/json",
        "Authorization": f"Bearer {TOKEN}"
    }
    try:
        res = requests.post(API_URL, json=payload, headers=headers, timeout=20)
        return res.json().get("choices", [{}])[0].get("message", {}).get("content", "无内容")
    except Exception as e:
        return {"error": str(e)}
