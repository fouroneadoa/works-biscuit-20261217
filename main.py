import os

ENTRY = "I wrote only 'works on my machine' because step 2 was 'do not wake Biscuit'—11 kilos of my neighbour's dog asleep on the warm router—and some dependencies you simply don't document."


def validate_entry(text):
    if not text.strip():
        raise ValueError("entry must not be empty or only whitespace")
    if not 1 <= len(text) <= 280:
        raise ValueError("entry must be between 1 and 280 characters")
    return text


def output_dir():
    return os.environ.get("MAKEFUN_OUTPUT_DIR") or os.environ.get("OUT_DIR") or "/output"


def encode_entry(text):
    data = validate_entry(text).encode("utf-8")
    if data.decode("utf-8") != text:
        raise ValueError("entry must round-trip as UTF-8")
    return data


def main():
    data = encode_entry(ENTRY)
    directory = output_dir()
    os.makedirs(directory, exist_ok=True)
    path = os.path.join(directory, "entry.txt")
    with open(path, "wb") as handle:
        handle.write(data)


if __name__ == "__main__":
    main()
