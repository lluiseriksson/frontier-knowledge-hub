# Sweep #17664 — Metric Properties of Heisenberg Continued Fractions (`arXiv:2612.06576`, Cycle #1437)

- **Date:** 2026-12-07
- **Paper:** *On metric properties of Heisenberg continued fractions in R^3*, `arXiv:2612.06576` (`math.NT / math.CA`)
- **Contribution:** [#16517 — `contributions/2026-12-07_heisenberg_continued_fractions_metric/NOTE.md`](../contributions/2026-12-07_heisenberg_continued_fractions_metric/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-07-17694` | **Lemma ID:** `LEM-2026-12-07-333316796`
- **Verification:** **CLEAN PASS** — 20/20 Lean 4.36.0 zero-axiom theorems + exact Z[i] Siegel integrality & 3x3 Q_n convergent recurrence verifier (SHA-256 `b70ad6f00e33d01a5be3e00be37a8d1c302d9c4b9e98c355bbdd9754044cd82d`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
Proved geometric/Siegel integrality equivalence H(Z)=S(Z) via (1+i)-divisibility of (a+bi) when (a^2+b^2)/2 is an integer.
Iterated the 3x3 Heisenberg convergent matrix recurrence Q_n giving [0; gamma_1..gamma_n] = (r_n/q_n, p_n/q_n) with exponential growth |q_n| >= 2^{n/2}.
Established explicit asymptotic scaling |q_{n+1}| ~ |beta_{n+1} q_n| within constant 16 R^2 and Koranyi-Cygan cylinder control.
