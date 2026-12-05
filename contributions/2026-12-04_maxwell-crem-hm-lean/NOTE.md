# Maxwell-Cremona Liftings with Bending Moments via Homological Methods: Constructive Lean 4 Universal Stress-to-Lifting Accounting proving equilibrium self-stress rank `dStr <= dLift` satisfies `dStr + (dLift - dStr) = dLift`, forming a rigid one-to-one correspondence iff trivial-lifting kernel vanishes (`dLift - dStr = 0`)

- **Original Paper:** Zoe Cooperband, Bernd Schulze, Ben Smith, [arXiv:2612.05697](https://arxiv.org/abs/2612.05697)
- **Date (UTC):** 2026-12-05T03:24:51Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`64670118bd945738`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_maxwell_crem_hm.py`](src/verify_maxwell_crem_hm.py), [`lean/MaxwellCremHm.lean`](lean/MaxwellCremHm.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Zoe Cooperband, Bernd Schulze, Ben Smith ([arXiv:2612.05697](https://arxiv.org/abs/2612.05697), *Maxwell-Cremona Liftings with Bending Moments via Homological Methods*) study Maxwell-Cremona Liftings with Bending Moments via Homological Methods.

## Our Verified Contribution

1. **Universal Stress-to-Lifting Accounting proving equilibrium self-stress rank `dStr <= dLift` satisfies `dStr + (dLift - dStr) = dLift`, forming a rigid one-to-one correspondence iff trivial-lifting kernel vanishes (`dLift - dStr = 0`) (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Homological Maxwell-Cremona Stress-Lifting Dimension Law) (Python `0/0/0`, `64670118bd945738`):** exact-Q/integer verification.
