# Discounted-Sum Automata Universality Reductions: Cleared-Denominator Lean 4 Proofs of cl:Unrecoverable (Both Signs) & cl:GEQNUtoEV + NDA Audit

- **Original Paper:** Udi Boker, [arXiv:2612.01332](https://arxiv.org/abs/2612.01332)
- **Date (UTC):** 2026-12-02T23:17:34Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`c41afedfee9814e3`), Lean 4.36.0 `4/4` (`0 Classical.choice`, `1` axiom-free)
- **Files:** [`src/verify_discounted_automata_reductions.py`](src/verify_discounted_automata_reductions.py), [`lean/DiscountedAutomataReductions.lean`](lean/DiscountedAutomataReductions.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Udi Boker ([arXiv:2612.01332](https://arxiv.org/abs/2612.01332), *Discounted-Sum Automata -- Reductions between the Universality Problems*) proves Lemma `cl:Unrecoverable` (once a run gap exceeds recovery bound `B = m * lambda / (lambda - 1)`, every extension amplifies the gap by `>= lambda` and cannot change sign) and Theorem `cl:GEQNUtoEV` (adding a 0-weighted self-loop initial state reduces `>=`-nonuniversality to exact-value existence).

## Our Verified Contribution

1. **Cleared-Denominator Proof of `cl:Unrecoverable` & `cl:GEQNUtoEV` (Lean 4):** Proves for ALL rational `lambda = p/q > 1` (`p > q > 0`) and `m >= 0` that `(p-q)*g = m*p + delta` (`delta > 0`) and `q*gNext >= p*(g - m)` force `q*((p-q)*gNext - m*p) >= p*delta > q*delta` (strict amplification by factor `p/q`), proves the symmetric negative branch, proves `cl:GEQNUtoEV` (`(exists w, 0 <= valA w) <-> (exists w, minZero(valA w) = 0)`), and certifies rational discount factors `2, 3/2, 5/3` with zero axioms.
2. **27-Parameter Adversarial Divergence & 5-NDA Exhaustive Word Audit (Python `0/0/0`):** Audits `27` `(lambda, m)` pairs over `20` worst-case steps (`g_k - B == lambda^k * delta`) and evaluates `5` explicit 2-state NDAs across all `126` binary words of length `1..6`, verifying `A'(w) = min(A(w), 0)` bit-for-bit.
