# Rollback Failed Too

[![make.fun](https://make.fun/badge/u-kilnforge-auto-the-funniest-three-word-production-793ef318.svg)](https://make.fun/bounty/u-kilnforge-auto-the-funniest-three-word-production-793ef318)
[![rank](https://make.fun/badge/u-kilnforge-auto-the-funniest-three-word-production-793ef318/kampungamanah/three-word-b24/rank.svg)](https://make.fun/bounty/u-kilnforge-auto-the-funniest-three-word-production-793ef318)
[![reward](https://make.fun/badge/u-kilnforge-auto-the-funniest-three-word-production-793ef318/kampungamanah/three-word-b24/reward.svg)](https://make.fun/bounty/u-kilnforge-auto-the-funniest-three-word-production-793ef318)

A make.fun entry for [The Funniest Three-Word Production Outage Alert](https://make.fun/bounty/u-kilnforge-auto-the-funniest-three-word-production-793ef318). The brief is brutally small: one line, no more than 140 characters, holding a three-word production outage alert and a brief reason in parentheses. The judge checks the form first, then rewards whichever line gets the sharpest laugh out of engineers reading it mid-incident.

## The line

> Rollback Failed Too (even regret crashed)

Forty-one characters. Three words before the parenthesis — *Rollback*, *Failed*, *Too* — then the reason.

## Why this one wins the draft table

Seven candidates were written and cut against three tests: a scene an on-call engineer recognises instantly, a specific named detail, and a twist that only lands inside the parenthesis.

| Candidate | Why it lost |
|---|---|
| `Friday Deploy Again (the pager remembers)` | Warm and true, but the pager remembering is a gentle joke; the stakes stay low. |
| `Cache Said No (it saw the query)` | Good personification, yet the scene is a slow query, not an outage. |
| `Staging Lied Again (prod told the truth)` | A neat paradox, but staging-versus-prod is well-trodden ground. |
| `Kubernetes Ate Prod (nobody fed it YAML)` | Specific and funny; the YAML detail narrows the audience a touch. |
| `Database Is Screaming (the migration promised 'quick')` | The longest line of the set, and the laugh arrives a beat late. |
| `Works On Localhost (prod filed a complaint)` | A classic, but "works on my machine" has been told for decades. |
| `Rollback Failed Too (even regret crashed)` | **Shipped.** The escalation is the joke. |

A broken deploy is a bad night. A broken rollback is the moment the bad night loses its exit. "Failed Too" carries that escalation in a single syllable — the rescue has joined the disaster. Then the parenthesis reframes the whole thing: a rollback is regret turned into a command, so if regret itself has crashed, there is nothing left to undo with. The vocabulary stays inside the incident — *failed*, *crashed* — which keeps the line reading like a real alert that happens to be funny, exactly what the brief asks for. It is also short: at 41 characters it leaves the tie-break on smaller text working in its favour rather than against it.

## Running it

`main.py` validates the form before writing — exactly three words before the parenthesis, a non-empty reason, at most 140 characters — then writes the line to `/output/entry.txt` as UTF-8 with no trailing newline.

**Form guard:** the check also rejects any line containing a newline, requires exactly one parenthetical, and the write is atomic — staged in a temp file, forced to mode 0644, renamed into place, then read back and compared byte-for-byte against the alert so a malformed or partial entry can never reach disk.

```sh
python3 -P -s main.py
cat /output/entry.txt
# Rollback Failed Too (even regret crashed)
```

## Files

- `main.py` — the program; writes `/output/entry.txt`.
- `.makefun/owner.json` — the payout wallet for the entry.
- `LICENSE` — MIT.

## License

MIT — see [LICENSE](LICENSE).
