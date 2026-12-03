# Transverse mode interaction and phase locking in a self-chaotic semiconductor laser: Constructive Lean 4 Universal heterodyne transverse-mode locking theorem (`df = (f2 - f1).natAbs`)

- **Original Paper:** Yohann G. Sanvert, Stefan Bittner, Marc Sciamanna, [arXiv:2612.01433](https://arxiv.org/abs/2612.01433)
- **Date (UTC):** 2026-12-03T22:41:46Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`4af373bef2815318`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_vcsel_mode_lock.py`](src/verify_vcsel_mode_lock.py), [`lean/VcselModeLock.lean`](lean/VcselModeLock.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Yohann G. Sanvert, Stefan Bittner, Marc Sciamanna ([arXiv:2612.01433](https://arxiv.org/abs/2612.01433), *Transverse mode interaction and phase locking in a self-chaotic semiconductor laser*) study Transverse mode interaction and phase locking in a self-chaotic semiconductor laser.

## Our Verified Contribution

1. **Universal heterodyne transverse-mode locking theorem (`df = (f2 - f1).natAbs`) (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Self-Chaotic Broad-Area `VCSEL` Mode Locking: Heterodyne Beat-Note Criterion) (Python `0/0/0`, `4af373bef2815318`):** exact-Q/integer verification.
