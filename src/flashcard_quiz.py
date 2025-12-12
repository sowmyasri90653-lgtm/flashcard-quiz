import json
import random
from pathlib import Path

def load_flashcards(path: str = "data/flashcards.json"):
    p = Path(path)
    if not p.exists():
        print(f"No flashcards found at {path}")
        return []
    with p.open(encoding="utf-8") as f:
        return json.load(f)

def main():
    print("=== Flashcard Quiz ===")
    flashcards = load_flashcards()
    if not flashcards:
        return

    random.shuffle(flashcards)
    score = 0
    total = len(flashcards)

    for i, card in enumerate(flashcards, start=1):
        print(f"\nQuestion {i}/{total}: {card['question']}")
        answer = input("Your answer: ").strip()
        if answer.lower() == card['answer'].lower():
            print("✅ Correct!")
            score += 1
        else:
            print(f"❌ Wrong! Correct answer: {card['answer']}")

    print("\n=== Quiz Finished ===")
    print(f"Score: {score}/{total} ({score/total*100:.2f}%)")

if __name__ == "__main__":
    main()
