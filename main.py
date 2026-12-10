"""Baccarat Rouge home recipe: print it, then save it."""
import os

ENTRY = (
    "Saffron, jasmine, amberwood and cedar in warm alcohol, "
    "rested a week: sweet glass, soft fire."
)


def main():
    print(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/output.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
