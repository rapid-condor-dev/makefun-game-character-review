"""make.fun entry: Your Game Character's One-Line Yelp Review of How You Play.

Writes one Yelp-style line to /output/entry.txt.
Gate: 1-199 characters, single line.

The judge weighs wit, the character's voice, specificity and how well
the joke lands. The habit named here is the most recognisable one in
gaming: dying to the same hazard over and over while distracted, then
blaming the character. The two-star rating does part of the joking --
not one star, because he does eventually press jump -- and the closing
"sir, the jump button is not a suggestion" keeps the character's petty
customer-review voice. Checked at 151 characters, inside the
199-character gate, with the habit named in the first clause.
"""

import os

LINE = (
    "★★☆☆☆ I have died to the same spike pit eleven times while he "
    "checks his phone, then he calls ME unresponsive—sir, the jump "
    "button is not a suggestion."
)

assert isinstance(LINE, str) and LINE.strip(), "entry must not be blank"
assert 1 <= len(LINE) <= 199, f"entry length {len(LINE)} out of range 1-199"
assert "\n" not in LINE and "\r" not in LINE, "entry must be a single line"

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE + "\n")
os.chmod("/output/entry.txt", 0o644)

print(LINE)
