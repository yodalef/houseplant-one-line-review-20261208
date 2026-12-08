# Your Houseplant's One-Line Review of You
# One line in the houseplant's voice, reviewing its keeper.
# The plant is the judge: effort praised, watering condemned.
# Drowning and thirst in one line: the keeper's timing is always wrong.
import os

TEXT = "Five stars for effort, one star for watering: he waters me when I am already drowning and forgets me when I am thirsty."
LIMIT = 199

def entry():
    text = TEXT.strip()
    assert text, "entry text must not be empty"
    assert len(text) <= LIMIT, f"entry text is {len(text)} chars, over limit {LIMIT}"
    return text

def main():
    text = entry()
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text + "\n")

if __name__ == "__main__":
    main()
