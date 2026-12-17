#!/usr/bin/env python3
"""u-bryanphan-the-funniest-2030-prediction-in-one-line-52acb5b1 entry: second beat, compressed, revised."""
from pathlib import Path
PARTS=("By 2030, earbuds will translate every language live, mostly so ", "tourists can ask to pet strangers' dogs in the respectful formal tense.")
def emit():
    out=Path("/output/entry.txt")
    out.parent.mkdir(parents=True,exist_ok=True)
    out.write_text("".join(PARTS),encoding="utf-8")
if __name__=="__main__":
    emit()
