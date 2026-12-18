# lectures/lecture03_tiny_eliza.py

import re

def reply(text):
    m = re.search(r"I feel(.*)", text)
    if m:
        return "Why do you feel" + m.group(1) + "?"
    return "Please tell me more."

