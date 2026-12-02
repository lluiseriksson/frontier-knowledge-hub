# Sweep #398 — Quantum Advantage in Generative Modeling: OUR 4.24x IQP TV Hardness Sharpening (1/2000->11/5184), >4.15x Fraction Boost & Factor-2 Sharpness Witness in Lean 4 (`arXiv:2612.02404`)

- **Date (UTC):** 2026-12-02T19:13:44Z
- **Original author(s):** Andrii Kurkin, Riccardo Molteni & Vedran Dunjko ([arXiv:2612.02404](https://arxiv.org/abs/2612.02404))
- **Contribution:** `contributions/2026-12-02_quantum-generative-pac-4p24x-iqp-hardness-and-cond-sampler-sharpness-lean` (#380)
- **Verification:** Python `0/0/0` (`5b2e7470525d2eaa`), Lean 4.36.0 `3/3` (`0 Classical.choice`, `1` axiom-free)
- **Key verified results:**
  - **OUR `4.24x` IQP Generation-Hardness Tolerance Sharpening (`thm:iqp-joint` & `lem:iqp-avg`):** proves global optimality of Paley-Zygmund threshold `alpha = 1/3` (`4q^3 - 27a(q-a)^2 = (3a-q)^2(4q-3a) >= 0`), raising `lem:iqp-avg` from `1/384` to **`23/5184 > 1/226`** at the same `1/24` fraction, and `thm:iqp-joint` from `1/2000` to **`11/5184 > 1/472`** (`>4.24x`), while boosting the good cubic-polynomial fraction at `1/2000` from `1/24` to **`> 1/6`** (`>4.15x`).
  - **OUR Asymptotic Sharpness Witness for `lem:cond-sampler`:** proves constructively in Lean 4 that an explicit `2x2` joint family attains `||J - D_C||_TV = eps` with `E_mu ||D_x - Q_x||_TV = eps*(2+2eps)/(1+2eps) -> 2*eps`, showing the factor `2` in `lem:cond-sampler` is asymptotically unimprovable.
