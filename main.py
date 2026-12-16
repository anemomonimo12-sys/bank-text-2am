import os

LINE = "ALERT 2:31 AM: $198.99 on Amazon for a life-size cardboard Danny DeVito. Balance: $3.72. He's moving in. I'm moving out."

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)

if __name__ == "__main__":
    main()
