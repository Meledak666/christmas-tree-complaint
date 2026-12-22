"""The tree has kept receipts all December."""

LINE = (
    "Since 1 December I have carried 9 metres of tinsel without one drink of "
    "water; this morning you opened 14 presents under me and thanked Santa."
)


def tree_says():
    return LINE


if __name__ == "__main__":
    import os

    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(tree_says())
