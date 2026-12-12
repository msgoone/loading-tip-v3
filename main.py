import os

TIP = "Tip: answer that email now, or in 3 days it respawns as a 30-minute meeting."


def main() -> None:
    assert len(TIP) <= 160, len(TIP)
    assert len(TIP.split()) <= 25, len(TIP.split())
    assert TIP.count(".") == 1 and TIP.endswith(".")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TIP)


if __name__ == "__main__":
    main()
