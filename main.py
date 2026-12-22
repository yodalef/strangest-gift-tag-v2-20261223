import os

ENTRY = (
    "To: Dad. From: the smoke alarm. Thanks for the batteries last Tuesday. "
    "I only scream at 3 a.m. because I miss you."
)
LIMIT = 120


def main():
    assert len(ENTRY) <= LIMIT, len(ENTRY)
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w") as f:
        f.write(ENTRY)
    print(f"wrote {len(ENTRY)} chars (limit {LIMIT})")


if __name__ == "__main__":
    main()
