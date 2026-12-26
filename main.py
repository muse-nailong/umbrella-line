import os

ENTRY = "I didn't quit in the storm; I unionized after the third gust flipped me inside out and you still called it 'a little rain.'"

assert "\n" not in ENTRY
assert len(ENTRY) <= 200

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(ENTRY)
print(ENTRY)
