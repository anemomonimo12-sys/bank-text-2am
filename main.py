import os

LINE = "ALERT 2:13 AM: $412 on eBay for vintage Beanie Babies. Balance: $19.03. I've started telling the other accounts we're just roommates now."

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)

if __name__ == "__main__":
    main()
