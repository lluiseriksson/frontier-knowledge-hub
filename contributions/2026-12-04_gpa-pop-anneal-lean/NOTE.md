# GPA: Generative Population Annealing for Test-Time Sequence Design with Pretrained Generative Models: Constructive Lean 4 Universal Population-Annealing Fitness Ascent proving elitist temperature-schedule fitness `f0 <= f1 <= f2` guarantees monotone test-time sequence improvement `f0 <= f2` with exact telescoping gain `(f1 - f0) + (f2 - f1) = f2 - f0`

- **Original Paper:** Anirban Sarkar, Alejandra Duran, Peter K Koo, [arXiv:2612.04555](https://arxiv.org/abs/2612.04555)
- **Date (UTC):** 2026-12-05T03:24:51Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`a376ca97b7a25eeb`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_gpa_pop_anneal.py`](src/verify_gpa_pop_anneal.py), [`lean/GpaPopAnneal.lean`](lean/GpaPopAnneal.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Anirban Sarkar, Alejandra Duran, Peter K Koo ([arXiv:2612.04555](https://arxiv.org/abs/2612.04555), *GPA: Generative Population Annealing for Test-Time Sequence Design with Pretrained Generative Models*) study GPA: Generative Population Annealing for Test-Time Sequence Design with Pretrained Generative Models.

## Our Verified Contribution

1. **Universal Population-Annealing Fitness Ascent proving elitist temperature-schedule fitness `f0 <= f1 <= f2` guarantees monotone test-time sequence improvement `f0 <= f2` with exact telescoping gain `(f1 - f0) + (f2 - f1) = f2 - f0` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Generative Population Annealing (GPA) Elite-Fitness Telescoping Ascent) (Python `0/0/0`, `a376ca97b7a25eeb`):** exact-Q/integer verification.
