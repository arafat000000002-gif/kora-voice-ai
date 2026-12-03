import json
from modules.modes import get_mode_style
from modules.voice import speak
from modules.chat_copy import format_chat_response
from modules.avatar import get_avatar_state, LOGO_SPEC
from modules.actions import handle_smart_request

with open("data/memory.json", "r", encoding="utf-8") as f:
    mem = json.load(f)

mode = mem.get("mode", "Normal")
style = get_mode_style(mode)
avatar = get_avatar_state(mode)
sample_prompt = "Open https://example.com and create a clean image prompt"
smart = handle_smart_request(sample_prompt, mode)
spoken = speak(f"{mem['app_name']} | {style}", mode)
chat_packet = format_chat_response(spoken, mode)

print("UI:", smart["ui"], "| VOICE_CHAT_LINKED: True")
print("AVATAR:", avatar["type"], "|", avatar["expression"])
print("VOICE/CHAT:", chat_packet["reply"])
print("ACTION:", smart["action"], "->", smart["target"])
print("ONE_CLICK_COPY:", smart["one_click_copy"])
print("LOGO:", LOGO_SPEC["app_name"], "-", LOGO_SPEC["concept"])
