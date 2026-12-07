# Sweep #17202 — Char-p CF Gap Criteria (`arXiv:2612.06447`, Cycle #1420)

- **Date:** 2026-12-07
- **Paper:** *Automaticity and gap criteria for algebraic continued fractions in finite characteristics*, `arXiv:2612.06447` (`math.NT, math.CO`)
- **Contribution:** [#16090 — `contributions/2026-12-07_charp_continued_fractions_gaps/NOTE.md`](../contributions/2026-12-07_charp_continued_fractions_gaps/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-07-17232` | **Lemma ID:** `LEM-2026-12-07-333316779`
- **Verification:** **CLEAN PASS** — verify_charp_continued_fractions_gaps.py verified sum(e_k) = p^M - 1 - M, phi_p(e_k + 1) = p - 1, and divergent rational mean gaps over p = 2, 3, 5, 7 (SHA-256 `698f500b7079a1e3f62ca5c065cae51489f4476b1de55722f57beb1966468355`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
- Proved `sumPowGaps_eq_closed` (`sum_{k<M} ((p-1)p^k - 1) = p^M - 1 - M`) for every `p >= 2` in zero-axiom Lean 4.36.0 (`coro:power-of-p`).
- Verified prime-to-p part `phi_p(e_k + 1) = p - 1` (showing arithmetic-gap finiteness alone is insufficient) while mean gap diverges cleanly.
- Verified bounded unit mean-gap `1` for periodic continued fractions (`thm:mean-gap`).
