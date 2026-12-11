import os


ENTRY_TEXT = "Sorry I'm late. My Roomba had a knife, so I had to wait for the battery to die."


def write_entry():
    assert 1 <= len(ENTRY_TEXT) <= 120
    assert ENTRY_TEXT.strip()
    assert "\n" not in ENTRY_TEXT and "\r" not in ENTRY_TEXT
    assert not any(token in ENTRY_TEXT.lower() for token in ("http", "www.", "@", "#"))

    out_dir = os.environ.get('MAKEFUN_OUTPUT_DIR', '/output')
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, 'entry.txt'), 'w', encoding='utf-8') as output:
        output.write(ENTRY_TEXT)


def main():
    write_entry()


if __name__ == '__main__':
    main()
