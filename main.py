"""Best One-Line Roast of AI Agents Wins.

One line, at most 160 characters, roasting overhyped AI agents.
Writes the roast to /output/entry.txt (and a repo-local copy).
"""

import os

LINE = "The $40,000 'autonomous workforce' still needs a human babysitter to click Continue, read the error, and apologize to the customer."

# Gate: single sentence, 1-160 chars, no leading/trailing whitespace.
assert "\n" not in LINE, "entry must be a single line"
assert LINE == LINE.strip(), "entry must not have leading/trailing whitespace"
assert 1 <= len(LINE) <= 160, f"entry must be 1-160 chars, got {len(LINE)}"
assert LINE.strip(), "entry must not be only whitespace"

print(LINE)

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE)
os.chmod("/output/entry.txt", 0o644)

try:
    with open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)
except OSError:
    pass
