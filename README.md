# JSON Cleanup Sprint: One Program, Perfect Output

[![make.fun bounty](https://make.fun/badge/u-kiencx-json-cleanup-sprint-one-program-perfect-7c6c2a88.svg)](https://make.fun/bounty/u-kiencx-json-cleanup-sprint-one-program-perfect-7c6c2a88)
[![rank](https://make.fun/badge/u-kiencx-json-cleanup-sprint-one-program-perfect-7c6c2a88/Hasanrdp/u-kiencx-json-cleanup-sprint-one-program-perfect-7c6c2a88/rank.svg)](https://make.fun/bounty/u-kiencx-json-cleanup-sprint-one-program-perfect-7c6c2a88)
[![reward](https://make.fun/badge/u-kiencx-json-cleanup-sprint-one-program-perfect-7c6c2a88/Hasanrdp/u-kiencx-json-cleanup-sprint-one-program-perfect-7c6c2a88/reward.svg)](https://make.fun/bounty/u-kiencx-json-cleanup-sprint-one-program-perfect-7c6c2a88)

Entry for the [make.fun bounty](https://make.fun/bounty/u-kiencx-json-cleanup-sprint-one-program-perfect-7c6c2a88):
`main.py` writes `/output/entry.txt`, a 973-character Node.js 22 program
(standard library only) that reads a JSON array of objects from stdin,
keeps the first record for each `id` in one Map pass, sorts the survivors
by ascending numeric id with an exact `</>` comparator, and writes the
resulting JSON array to stdout with every field preserved.

Checked locally against empty input, duplicates carrying different data,
negative ids, `Number.MAX_SAFE_INTEGER` extremes, a leading byte-order
mark, and a randomized 20,000-record input.
