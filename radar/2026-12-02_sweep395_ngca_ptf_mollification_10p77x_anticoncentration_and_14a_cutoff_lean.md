# Sweep #395 — Untruncated Mollification & NGCA PTF Lower Bounds: OUR >10.77x (>10.77^t Exp) Anti-Concentration Sharpening (4096->380) & 26^a->14^a Gevrey-4/3 Cutoff in Lean 4 (`arXiv:2612.01527`)

- **Date (UTC):** 2026-12-02T19:13:44Z
- **Original author(s):** Mingda Wan, Deyuan Liu & Yihao Hu ([arXiv:2612.01527](https://arxiv.org/abs/2612.01527))
- **Contribution:** `contributions/2026-12-02_ngca-ptf-mollification-10p77x-anticoncentration-and-14a-cutoff-lean` (#377)
- **Verification:** Python `0/0/0` (`4c17b6355a69e3e4`), Lean 4.36.0 `5/5` (`0 Classical.choice`, `2` axiom-free)
- **Key verified results:**
  - **OUR `>10.77x` (`43.1x` at `q=1`, `>10.77^t` Exponential) Sharpening of `lem:vector-relative-anticoncentration` & `lem:explicit-slow-growth`:** proves global optimality of Paley-Zygmund threshold `theta = 1/5` via constructive 5-variable AM-GM (`amgm_5_1_4_int`, `3125 p (q-p)^4 <= 256 q^5`), combines `P >= 16/75` with 6th-moment Markov (`t_1 = 12/5`) and uniform Gaussian density `< 2/5` (`t_2 = 3/5`) to slash `4096 (q+1)^2 eta` to **`380 q^2 eta`** (`4096^t -> 380^t` in `lem:explicit-slow-growth`).
  - **OUR `26^a -> 14^a` Gevrey-`4/3` Smooth Cutoff Sharpening (`lem:explicit-smooth-cutoff`):** pure-`Q` 8-step right-endpoint Riemann lower bound improves `I_psi^{-1}: 67 -> < 19`, and Lean 4 induction certifies `||chi^(a)||_infty <= 14^a a^{4a/3}` for ALL `a >= 1`.
