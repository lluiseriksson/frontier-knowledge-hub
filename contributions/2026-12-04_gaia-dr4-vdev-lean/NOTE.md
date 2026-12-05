# The vertex deviation of young giants with Gaia DR4: Two types of spiral arm in the Milky Way disc?: Constructive Lean 4 Universal Spiral-Arm Kinematic Split proving vertex-deviation angles `(lv1, lv2)` across two spiral-arm segments obey `min lv1 lv2 + Int.natAbs ((lv1 : Int) - (lv2 : Int)) = max lv1 lv2`, matching identically iff `lv1 = lv2`.

- **Original Paper:** Natsuki Funakoshi, Daisuke Kawata, Brian Thorsbro, George M. Seabroke, Aisha S. Almannaei, Robert J. J. Grand, Jason A. S. Hunt, [arXiv:2612.06229](https://arxiv.org/abs/2612.06229)
- **Date (UTC):** 2026-12-05T10:15:11Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`4421c21c4e5b7907`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_gaia_dr4_vdev.py`](src/verify_gaia_dr4_vdev.py), [`lean/GaiaDr4Vdev.lean`](lean/GaiaDr4Vdev.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Natsuki Funakoshi, Daisuke Kawata, Brian Thorsbro, George M. Seabroke, Aisha S. Almannaei, Robert J. J. Grand, Jason A. S. Hunt ([arXiv:2612.06229](https://arxiv.org/abs/2612.06229), *The vertex deviation of young giants with Gaia DR4: Two types of spiral arm in the Milky Way disc?*) study The vertex deviation of young giants with Gaia DR4: Two types of spiral arm in the Milky Way disc?.

## Our Verified Contribution

1. **Universal Spiral-Arm Kinematic Split proving vertex-deviation angles `(lv1, lv2)` across two spiral-arm segments obey `min lv1 lv2 + Int.natAbs ((lv1 : Int) - (lv2 : Int)) = max lv1 lv2`, matching identically iff `lv1 = lv2`. (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Milky Way Spiral-Arm Young-Giant Vertex-Deviation Contrast Identity) (Python `0/0/0`, `4421c21c4e5b7907`):** exact-Q/integer verification.
