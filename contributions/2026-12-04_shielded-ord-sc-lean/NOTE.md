# Shielded order: Constructive Lean 4 Universal Order-Shielding Gain proving shielded critical pair-breaking field `bShld` strictly exceeding unshielded bare limit `1 <= bBare` (`bBare < bShld`) provides positive protection margin `bShld - bBare` with `1 ≤ bShld - bBare`, `bShld - bBare < bShld`, and `(bShld - bBare) + bBare = bShld`.

- **Original Paper:** Tim Kokkeler, F. Sebastian Bergeret, Tero T. Heikkilä, [arXiv:2611.37430](https://arxiv.org/abs/2611.37430)
- **Date (UTC):** 2026-12-05T13:50:46Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`aa62d95d583f0873`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_shielded_ord_sc.py`](src/verify_shielded_ord_sc.py), [`lean/ShieldedOrdSc.lean`](lean/ShieldedOrdSc.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Tim Kokkeler, F. Sebastian Bergeret, Tero T. Heikkilä ([arXiv:2611.37430](https://arxiv.org/abs/2611.37430), *Shielded order*) study Shielded order.

## Our Verified Contribution

1. **Universal Order-Shielding Gain proving shielded critical pair-breaking field `bShld` strictly exceeding unshielded bare limit `1 <= bBare` (`bBare < bShld`) provides positive protection margin `bShld - bBare` with `1 ≤ bShld - bBare`, `bShld - bBare < bShld`, and `(bShld - bBare) + bBare = bShld`. (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Shielded Superconducting-Order Critical-Field Protection Enhancement Bound) (Python `0/0/0`, `aa62d95d583f0873`):** exact-Q/integer verification.
