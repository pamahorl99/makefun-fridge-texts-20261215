import os

# Final (124 chars, gate is 1-160): the fridge as a dry, slightly needy
# witness — third visit of the night, the "nothing to eat" stare at a full
# shelf, shredded cheese from the bag, and a receipts punchline.
ENTRY = (
    "3am. third visit tonight. you stared, said 'there's nothing to eat,' "
    "then ate shredded cheese from the bag. i keep receipts."
)

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(ENTRY)
