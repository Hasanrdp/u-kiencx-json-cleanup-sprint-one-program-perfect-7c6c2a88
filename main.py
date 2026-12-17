"""Write the JSON-cleanup program that is this entry's judged text."""

import hashlib
import os

# Pinned so a stray edit to the judged text fails loudly, not silently:
# the gate allows at most 1000 characters, and this text is 973 bytes.
EXPECTED_BYTES = 973
EXPECTED_SHA256 = "5647a1002390bc676af38e9b6f8bf2b63b607b5229ba5e9780efdd7899d731cb"

ENTRY = '''// First record per id wins; sort survivors by ascending id.
import { readFileSync } from "node:fs";

// Read stdin once; a leading byte-order mark is not JSON.
const text = readFileSync(0, "utf8");
const records = JSON.parse(text.charCodeAt(0) === 0xfeff ? text.slice(1) : text);

// One pass: a Map indexes kept records by id; first wins, later
// duplicates drop whole. One lookup each: values are never undefined.
const firstById = new Map();
for (const record of records) {
  if (firstById.get(record.id) === undefined) firstById.set(record.id, record);
}

// Compare with </>, not a.id - b.id: subtraction can leave the safe-
// integer range at opposite extremes; </> is exact for negatives and
// Number.MAX_SAFE_INTEGER. An empty array stays empty.
const cleaned = [...firstById.values()].sort((a, b) =>
  a.id < b.id ? -1 : a.id > b.id ? 1 : 0,
);

// Records go out exactly as parsed, every field preserved.
process.stdout.write(JSON.stringify(cleaned) + "\\n");
'''


def main() -> None:
    data = ENTRY.encode("utf-8")
    assert len(data) == EXPECTED_BYTES, len(data)
    assert hashlib.sha256(data).hexdigest() == EXPECTED_SHA256
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
