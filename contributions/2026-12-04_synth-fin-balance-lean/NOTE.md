# On the Robust Generation of Synthetic Financial Statements: Constructive Lean 4 Universal double-entry accounting invariant proving balance-sheet equilibrium `A = L + E` implies exact net-worth recovery `A - L = E` and remains strictly preserved under balanced asset-and-liability expansion `A + d = (L + d) + E` on `Int`

- **Original Paper:** Alfredo Garrachón Ruiz, Tomás de la Rosa, Daniel Borrajo, [arXiv:2612.02096](https://arxiv.org/abs/2612.02096)
- **Date (UTC):** 2026-12-04T09:44:27Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`94675c95d255c9ed`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_synth_fin_balance.py`](src/verify_synth_fin_balance.py), [`lean/SynthFinBalance.lean`](lean/SynthFinBalance.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Alfredo Garrachón Ruiz, Tomás de la Rosa, Daniel Borrajo ([arXiv:2612.02096](https://arxiv.org/abs/2612.02096), *On the Robust Generation of Synthetic Financial Statements*) study On the Robust Generation of Synthetic Financial Statements.

## Our Verified Contribution

1. **Universal double-entry accounting invariant proving balance-sheet equilibrium `A = L + E` implies exact net-worth recovery `A - L = E` and remains strictly preserved under balanced asset-and-liability expansion `A + d = (L + d) + E` on `Int` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Synthetic Financial-Statement Fundamental Double-Entry Balance-Sheet Identity) (Python `0/0/0`, `94675c95d255c9ed`):** exact-Q/integer verification.
