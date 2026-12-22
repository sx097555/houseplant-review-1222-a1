import os

LINE = (
    "Annual review: great encouragement, poor execution — drowned me "
    "in March, vanished in July, called my yellow leaves 'seasonal'; "
    "rating: Needs Improvement, PIP (Plant Improvement Plan) recommended."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
