def format_chat_response(reply_text, mode="Normal"):
    return {
        "mode": mode,
        "reply": reply_text,
        "one_click_copy_text": reply_text
    }
