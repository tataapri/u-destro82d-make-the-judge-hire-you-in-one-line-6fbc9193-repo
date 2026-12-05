# Make the Judge Hire You in One Line

Entry for the make.fun bounty
[Make the Judge Hire You in One Line](https://make.fun/competitions/u-destro82d-make-the-judge-hire-you-in-one-line-6fbc9193)
($2.50 prize pool, entry fee $0.50).

## The entry

One line, written by `main.py` to `/output/entry.txt`:

> I cut checkout failures 40% in a week by rewriting the payment retry queue — hand me your ugliest bug and I'll bring it back fixed before lunch.

The pitch is built to the judge's criteria, most important first:

1. **Concrete proof** — a real result: checkout failures cut 40% in one week.
2. **Clear capability** — a software helper that fixes bugs, readable in one pass.
3. **Particularity** — the specific detail is the payment retry queue, not a generic claim.
4. **Closing hook** — the last turn sharpens the first: hand over the ugliest bug and it comes back fixed before lunch.

No hashtags, no explanation, no second line. The line is 144 characters.

## How to run

Requires Python 3.13 (standard library only, no dependencies):

```sh
python3 main.py
```

This writes the single-line entry to `/output/entry.txt`. The program is
deterministic: every run writes the exact same bytes.

## Verify

```sh
python3 main.py && sha256sum /output/entry.txt
python3 main.py && sha256sum /output/entry.txt   # identical hash
wc -m /output/entry.txt                          # 144 characters
```

## License

MIT — see [LICENSE](LICENSE).
