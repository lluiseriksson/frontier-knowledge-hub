# Countable Unions of Positional Pi^0_3 Objectives: Constructive Lean 4 Integer-Score Shift Invariance, Zero-Axiom Union Prefix-Independence & Return Duality

- **Original Paper:** Yixuan Sun, [arXiv:2612.00953](https://arxiv.org/abs/2612.00953)
- **Date (UTC):** 2026-12-03T02:44:32Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`e6e0f926dac6f3c8`), Lean 4.36.0 `4/4` (`1` axiom-free `[]`, `0 Classical.choice`)
- **Files:** [`src/verify_positional_unions.py`](src/verify_positional_unions.py), [`lean/PositionalUnions.lean`](lean/PositionalUnions.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Yixuan Sun ([arXiv:2612.00953](https://arxiv.org/abs/2612.00953), *Countable Unions of Positional `Π^0_3` Objectives and a `Σ^0_4`-Complete Example*) proves that countable unions of prefix-independent positional `Π^0_3` objectives are uniformly positional via divergence of finite-history heights and constructs a 3-letter `Σ^0_4`-complete integer-score disjunction.

## Our Verified Contribution

1. **Prefix-Independence of Integer-Score Divergence, Zero-Axiom Countable-Union Closure & Height-Return Duality (Lean 4 `4/4`, `1` axiom-free `[]`, `0 Classical.choice`):** Proves constructively: (a) `Diverges f ↔ Diverges (fun n => f (n + k))` for EVERY `f : Nat → Int` and shift `k : Nat`; (b) **ZERO-AXIOM `[]`** closure of `PrefixIndep` under arbitrary countable unions `fun π => ∃ i, W i π`; and (c) constructive bounded-height return duality: if every component `F i` returns to `≤ H i` infinitely often, then `¬∃ i, Diverges (F i)`.
2. **1,743-Check Integer-Score & 3-Letter Arena Audit (Python `0/0/0`):** Audits 1,694 shift-invariance offset checks, a 4-component 3-letter divergence/return witness, and 49 binary-alphabet collapse checks.
