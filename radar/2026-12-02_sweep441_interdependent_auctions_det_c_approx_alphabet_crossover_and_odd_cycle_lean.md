# Sweep #441 — Truthful Auctions with Interdependent Values: Complete Constructive Lean 4 Proofs of det:main, alphabet:main, thm:sos-parameter & Zero-Axiom Odd-Cycle rival:main Cert (`arXiv:2612.01633`)

- **Date (UTC):** 2026-12-02T21:09:28Z
- **Original author(s):** Michal Feldman ([arXiv:2612.01633](https://arxiv.org/abs/2612.01633))
- **Contribution:** `contributions/2026-12-02_interdependent-auctions-det-c-approx-alphabet-crossover-and-odd-cycle-lean` (#424)
- **Verification:** Python `0/0/0` (`e2cd20d28b0b8a2f`), Lean 4.36.0 `4/4` (`0 Classical.choice`, `1` axiom-free)
- **Key verified results:**
  - **Complete Constructive Lean 4 Proofs (`4/4`, `0 Classical.choice`, `1` axiom-free):** proves BOTH ex-post monotonicity and tight `c`-approximation of **Main Theorem `det:main`** for ALL rational `c = p/q >= 1`, the exact closed-form recurrence of **Theorem `alphabet:main`** (`eq:intro-alphabet`), exact dominance/crossover (`c* = 3 + 2*sqrt(3)`)/lower-bound-gap identities of **Theorem `thm:sos-parameter`**, and a ZERO-AXIOM cert for `6.4641 < 3+2*sqrt(3) < 6.4642` and `chi_f(C_3)=3, chi_f(C_5)=5/2, chi_f(C_7)=7/3` (**Theorem `rival:main`**).
  - **Executable Non-Separable Auction Audit:** verifies SOS, `c`-SC, monotonicity (`145` transitions), and `c`-approximation (`256` profiles) on non-separable 3-bidder `max`-type auctions (`c in {1, 3/2, 2, 3}`), plus `55` alphabet recurrence checks, `89` parameter points, and `6` odd cycles `C_3..C_13` (`0/0/0`).
