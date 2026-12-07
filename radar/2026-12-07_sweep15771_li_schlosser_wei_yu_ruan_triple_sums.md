# Sweep #15771 — Three Triple-Sum q-Identities of Wei, Yu and Ruan (`arXiv:2612.07805`, Cycle #1324)

- **Date:** 2026-12-07
- **Paper:** *Combinatorial proofs and refinements of three triple sums of Wei, Yu and Ruan*, `arXiv:2612.07805` (`math.CO`)
- **Contribution:** [#14749 — `contributions/2026-12-07_li_schlosser_wei_yu_ruan_triple_sums/NOTE.md`](../contributions/2026-12-07_li_schlosser_wei_yu_ruan_triple_sums/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-07-15801` | **Lemma ID:** `LEM-2026-12-07-333316683`
- **Verification:** **CLEAN PASS** — 16/16 exact Q[[q]] formal series equality checks across all 3 WYR identities pass (SHA-256 `3bff73770da256003c4dd8c6a981799c7b08d98f03efc17eebe1e7a62606e171`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
- Verified exact coefficient-by-coefficient equality of positive triple sum eq:main up to q^14 across 5 rational (a,b) pairs.
- Verified signed even triple sum eq:wyr-even up to q^12 across 4 exact (x,y) pairs over Q[[q]].
- Verified signed odd triple sum eq:wyr-odd (cleared of y - xyq denominator) up to q^12 across 4 exact (x,y) pairs plus Example 1 weights.
