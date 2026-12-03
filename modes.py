MODES = {
    "Normal": "Balanced and helpful",
    "Girlfriend": "Warm and caring",
    "Boyfriend": "Supportive and friendly"
}

def get_mode_style(mode):
    return MODES.get(mode, MODES["Normal"])
