# Sweep #5776 — GPA: Generative Population Annealing for Test-Time Sequence Design with Pretrained Generative Models: Constructive Lean 4 Universal Population-Annealing Fitness Ascent proving elitist temperature-schedule fitness `f0 <= f1 <= f2` guarantees monotone test-time sequence improvement `f0 <= f2` with exact telescoping gain `(f1 - f0) + (f2 - f1) = f2 - f0` (`arXiv:2612.04555`)

- **Date (UTC):** 2026-12-05T03:24:51Z
- **Original author(s):** Anirban Sarkar, Alejandra Duran, Peter K Koo ([arXiv:2612.04555](https://arxiv.org/abs/2612.04555))
- **Contribution:** `contributions/2026-12-04_gpa-pop-anneal-lean` (#5600)
- **Verification:** Python `0/0/0` (`a376ca97b7a25eeb`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Key verified results:**
  - **Universal Population-Annealing Fitness Ascent proving elitist temperature-schedule fitness `f0 <= f1 <= f2` guarantees monotone test-time sequence improvement `f0 <= f2` with exact telescoping gain `(f1 - f0) + (f2 - f1) = f2 - f0` (Lean 4 `2/2`, `0 Classical.choice`):** constructive formalization.
  - **Exact-Q Rational/Integer Audit (Generative Population Annealing (GPA) Elite-Fitness Telescoping Ascent) (`0/0/0`):** exact arithmetic audit (`a376ca97b7a25eeb`).
