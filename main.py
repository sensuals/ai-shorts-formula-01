# AI Shorts Formula — entry program
# Writes the locked formula text to /output/entry.txt

ENTRY = "PLACEHOLDER"

def main():
    import os
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)

if __name__ == "__main__":
    main()
