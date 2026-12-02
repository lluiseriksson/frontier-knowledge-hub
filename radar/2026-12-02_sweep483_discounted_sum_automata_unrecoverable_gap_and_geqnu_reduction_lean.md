# Sweep #483 — Discounted-Sum Automata Universality Reductions: Cleared-Denominator Lean 4 Proofs of cl:Unrecoverable (Both Signs) & cl:GEQNUtoEV + NDA Audit (`arXiv:2612.01332`)

- **Date (UTC):** 2026-12-02T23:17:34Z
- **Original author(s):** Udi Boker ([arXiv:2612.01332](https://arxiv.org/abs/2612.01332))
- **Contribution:** `contributions/2026-12-02_discounted-sum-automata-unrecoverable-gap-and-geqnu-reduction-lean` (#466)
- **Verification:** Python `0/0/0` (`c41afedfee9814e3`), Lean 4.36.0 `4/4` (`0 Classical.choice`, `1` axiom-free)
- **Key verified results:**
  - **Cleared-Denominator `cl:Unrecoverable` (Both Signs) & `cl:GEQNUtoEV` Proofs (Lean 4 `4/4`, `0 Classical.choice`, `1` axiom-free):** proves exact factor-`p/q` amplification of positive and negative unrecoverable gaps for all rational `lambda = p/q > 1`, proves the `min(A(w), 0) = 0` reduction, and gives a zero-axiom rational recovery-bound cert.
  - **27-Pair Adversarial Divergence & 5-NDA Word Audit (`0/0/0`):** verifies exact `lambda^k * delta` growth across `27` `(lambda, m)` pairs x `20` steps and verifies `A'(w) = min(A(w), 0)` across `5` NDAs x `126` words.
