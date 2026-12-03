UI_STYLE = {
    "theme": "Clean Modern Pro",
    "buttons": "Sharp/subtle minimal, non-cartoon",
    "voice_chat_linked": True
}

def handle_smart_request(user_text, mode="Normal"):
    text = user_text.strip()
    lower = text.lower()
    action = "chat_reply"
    target = None

    if "http://" in lower or "https://" in lower or "browser" in lower or "link" in lower:
        action = "open_url_or_browser"
        for part in text.split():
            if part.startswith("http://") or part.startswith("https://"):
                target = part
                break
        if not target:
            target = "https://www.google.com"
    elif "camera" in lower or "photo" in lower or "picture" in lower or "image" in lower or "create" in lower:
        action = "camera_or_image_studio"
        target = text

    steps = [
        "1. Understand the exact goal clearly",
        "2. Break into small, easy steps",
        "3. Provide ready-to-copy output"
    ]

    return {
        "mode": mode,
        "ui": UI_STYLE["theme"],
        "action": action,
        "target": target,
        "response": text,
        "one_click_copy": text,
        "breakdown_steps": steps
    }
