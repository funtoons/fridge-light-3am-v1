import os

ENTRY = "He ate the wedding-cake top saved for the anniversary 'to test the freezer,' will blame babysitter at breakfast — the freezer passed; the marriage is pending."

def main():
    assert 1 <= len(ENTRY) <= 160
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
