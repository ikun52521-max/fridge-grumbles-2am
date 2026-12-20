import os

LINE = (
    "At 2 AM you call it a 'quick look,' but I've watched you negotiate "
    "with cold pizza like it's a hostage with extra cheese."
)


def main() -> None:
    assert 1 <= len(LINE) <= 139
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
