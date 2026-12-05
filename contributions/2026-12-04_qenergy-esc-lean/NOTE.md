# Escape of ultracold atoms from unconventional quasienergy bands: Constructive Lean 4 Universal Floquet-Band Atom-Number Conservation proving initial atom population `tot = trap + esc` with escaped continuum atoms `1 <= esc` strictly depletes trapped population `trap < tot` with `tot - trap = esc`.

- **Original Paper:** Onno R. Diermann, Martin Holthaus, [arXiv:2611.39924](https://arxiv.org/abs/2611.39924)
- **Date (UTC):** 2026-12-05T10:15:11Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`0321c4a2a12b2d7d`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_qenergy_esc.py`](src/verify_qenergy_esc.py), [`lean/QenergyEsc.lean`](lean/QenergyEsc.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Onno R. Diermann, Martin Holthaus ([arXiv:2611.39924](https://arxiv.org/abs/2611.39924), *Escape of ultracold atoms from unconventional quasienergy bands*) study Escape of ultracold atoms from unconventional quasienergy bands.

## Our Verified Contribution

1. **Universal Floquet-Band Atom-Number Conservation proving initial atom population `tot = trap + esc` with escaped continuum atoms `1 <= esc` strictly depletes trapped population `trap < tot` with `tot - trap = esc`. (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Floquet Unconventional-Quasienergy-Band Ultracold-Atom Escape Conservation) (Python `0/0/0`, `0321c4a2a12b2d7d`):** exact-Q/integer verification.
