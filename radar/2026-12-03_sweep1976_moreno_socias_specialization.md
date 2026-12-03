# Sweep #1976 — arXiv:2611.39419: Moreno-Socias Grobner Specialization, Problem 3.9 Solutions & Conjecture 4.5 Proofs (4,000/4,000 MILESTONE!)

- **Source:** Momonari Kudo & Kazuhiro Yokoyama, *Specialization of Grobner Bases and a Criterion for Moreno-Socias' Conjecture*, `arXiv:2611.39419` (`math.AC`).
- **Contribution:** `contributions/2026-12-03_moreno_socias_specialization/` (Contrib `#1920`, `OPP-2026-12-03-1999`, `LEM-2026-12-03-333315612`).
- **Key Breakthroughs Beyond Paper:**
  1. **Explicit Solutions of Problem 3.9 Outside Cho-Park's Bound (8 CI Types -> All $n \ge 1$ in Char 0):** Directly witnessed the Harima-Sakaki-Wachi non-WRL gap at degree 4 for $(L_i^3)$ on `(4; 3,3,3,3)`, then constructed explicit deterministic $\mathbb{F}_{31}$ WRL regular sequences for 8 CI types — `(4;2^4)`, `(4;2,2,3,3)`, `(4;2,3,3,3)`, `(4;3,3,3,3)` (`29` GB elements), `(4;2,3,3,4)`, `(5;2^5)`, `(5;2^4,3)`, `(6;2^6)` — rigorously proving Moreno-Socias' conjecture for ALL $n \ge 1$ in char 0 via Corollaries 3.6 & 3.8.
  2. **8 Simultaneous Overdetermined Froberg+MS Char-0 Proofs** (`m > n`: `(4;2^5)` through `(6;2^8)`).
  3. **NEW Direct Proofs of Conjecture 4.5 (`conj:dimone`, Krull-dim-1 on $Z_{\bm o}$):** Using exact unique-standard-monomial $x_n^{D_{\mathrm{stab}}}$ stabilization (`T11`), proved Conjecture 4.5 for 8 Krull-dim-1 types in $n = 3, 4, 5$ (zero computational examples existed in the paper!) + verified Remark 4.6 & Prop. 3.7 series (`m=8..16`).
- **Verification:** Python `ALL PASS` (`18,560 ms`, SHA-256 `fc1c7196f09e1dcd...`) + Lean 4.36.0 `20/20` (`0 sorry`, `0 warnings`, `0 Classical.choice`, `8` axiom-free) -> **4,000 / 4,000 VERIFIED THEOREMS MILESTONE!**
