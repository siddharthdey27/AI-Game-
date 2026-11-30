import json, os, re, urllib.request

def mock_actions(text):
    words = text.lower().replace(",", " ").split(); actions = []
    for i, word in enumerate(words):
        if word in ("north", "south", "east", "west", "up", "down"): actions.append({"action": "move", "direction": word})
        elif word in ("look", "l"): actions.append({"action": "look"})
        elif word in ("take", "get", "pick") and i + 1 < len(words): actions.append({"action": "take", "item": words[i + 1]})
        elif word in ("drop", "use", "buy", "sell") and i + 1 < len(words): actions.append({"action": word, "item": words[i + 1]})
        elif word == "talk": actions.append({"action": "talk"})
    return actions or [{"action": "look"}]

def get_actions(text):
    if os.getenv("MOCK_LLM", "0") == "1": return mock_actions(text)
    body = json.dumps({"model": os.getenv("LLM_MODEL", "qwen3:4b"), "messages": [{"role": "user", "content": "Convert to a JSON array of actions with keys action, direction, item. No prose: " + text}], "temperature": 0}).encode()
    request = urllib.request.Request(os.getenv("LLM_BASE_URL", "http://localhost:11434/v1") + "/chat/completions", data=body, headers={"Content-Type": "application/json", "Authorization": "Bearer " + os.getenv("LLM_API_KEY", "none")})
    with urllib.request.urlopen(request, timeout=8) as response: raw = json.loads(response.read())
    content = re.sub(r"<think>.*?</think>", "", raw["choices"][0]["message"]["content"], flags=re.S).strip(); value = json.loads(content)
    return value if isinstance(value, list) else value["actions"]
