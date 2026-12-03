# Hopfion Models & Controlled Homotopies via Generalized Fold Maps: Constructive Lean 4 Universal Hopf Fibration S^3 -> S^2 Sphere Identity, U(1) Fiber Invariance & Zero-Axiom [] Hopf Kernel

- **Original Paper:** Yuta Nozaki, Darian Hall, Ivan I. Smalyukh, Yuya Koda, [arXiv:2612.03550](https://arxiv.org/abs/2612.03550)
- **Date (UTC):** 2026-12-03T11:43:35Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`06a994f35b48a000`), Lean 4.36.0 `3/3` (**`1` axiom-free `[]`**, `0 Classical.choice`)
- **Files:** [`src/verify_hopfion_fibration_s3_s2.py`](src/verify_hopfion_fibration_s3_s2.py), [`lean/HopfionFibrationS3S2.lean`](lean/HopfionFibrationS3S2.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Yuta Nozaki, Darian Hall, Ivan I. Smalyukh, and Yuya Koda ([arXiv:2612.03550](https://arxiv.org/abs/2612.03550), *Hopfion models and controlled homotopies via generalized fold maps*) construct explicit hopfion models and controlled homotopies via generalized fold maps.

## Our Verified Contribution

1. **Universal Hopf Fibration `S^3 -> S^2` Norm-Preservation Identity `(2(ac+bd))^2 + (2(bc-ad))^2 + (a^2+b^2-c^2-d^2)^2 = (a^2+b^2+c^2+d^2)^2`, Universal `U(1)` Fiber Invariance & Zero-Axiom `[]` Hopf-Image Kernel (Lean 4 `3/3`, `1` axiom-free `[]`, `0 Classical.choice`):** proves constructively exact sphere preservation and `U(1)` phase invariance across all integer 4-tuples.
2. **625-Tuple Hopf `S^3 -> S^2`, 9-Pair Rational Pythagorean `U(1)` Fiber Invariance & Linked North/South Pole Fibers Audit (Python `0/0/0`):** certifies exact Hopf circle fibers and orthogonal pole-fiber distance^2 `= 2`.
