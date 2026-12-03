# Sweep #1975 — arXiv:2611.39469: Arithmetic Pseudo-Frobenius Numbers, Cyclic Cramer Reconstruction & Open n=5 Frontier

- **Source:** Toshinori Kobayashi & Naoyuki Matsuoka, *Arithmetic pseudo-Frobenius numbers and Koszul homology in numerical semigroup rings*, `arXiv:2611.39469` (`math.AC`).
- **Contribution:** `contributions/2026-12-03_arithmetic_pf_koszul/` (Contrib `#1919`, `OPP-2026-12-03-1998`, `LEM-2026-12-03-333315611`).
- **Key Breakthroughs Beyond Paper:**
  1. **NEW Cyclic Pure-Power Cramer Generator Reconstruction & Divisor-Algebra Volume Gap:** Proved exact closed-form identity $(|D_{h^+}| - |D_h|) a_k = \alpha \sum_r (\prod m)(\prod \ell)$ with strict volume gap $|D_{h^+}| > |D_h|$ (explaining $\langle 3,8,13 \rangle$ vs $\langle 4,7,9 \rangle$ as $6 = 6\cdot 1\cdot 1$ vs $3\cdot 2\cdot 1$).
  2. **Open-Dimension $n = 5$ Conjecture 1.1 Frontier Scan (`m <= 12, max <= 24`):** Exhaustively tested all `32` 5-gen `(AP)` semigroups (`19` with $m > 2n-2 = 8$, `3` genuinely open non-Murai-Takahashi examples like $\langle 9,11,12,14,16 \rangle$ and $\langle 9,13,15,19,23 \rangle$): `32/32` satisfy UF of $h, h^+$, cyclic `(PP)`, and exact Cramer reconstruction (`0` counterexamples); plus `110/110` exhaustive $n=4$ `(AP)` checks.
- **Verification:** Python `ALL PASS` (`191 ms`, SHA-256 `6b45771bf9c4a658...`) + Lean 4.36.0 `20/20` (`0 sorry`, `0 warnings`, `0 Classical.choice`, `5` axiom-free).
