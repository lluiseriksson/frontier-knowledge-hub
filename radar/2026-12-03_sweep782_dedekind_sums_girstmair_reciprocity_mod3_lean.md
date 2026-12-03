# Sweep #782 — Values of Dedekind Sums & Girstmair's Conjecture: Constructive Lean 4 Universal S(1,c) Reciprocity, Mod-3 Divisibility & Zero-Axiom [] Coprime Pair Kernel (`arXiv:2612.03767`)

- **Date (UTC):** 2026-12-03T08:16:18Z
- **Original author(s):** Alessandro Lageler ([arXiv:2612.03767](https://arxiv.org/abs/2612.03767))
- **Contribution:** `contributions/2026-12-03_dedekind-sums-girstmair-reciprocity-mod3-lean` (#754)
- **Verification:** Python `0/0/0` (`0df1331cfdc0d8bd`), Lean 4.36.0 `3/3` (**`1` axiom-free `[]`**, `0 Classical.choice`)
- **Key verified results:**
  - **Universal `S(1,c)` Reciprocity, Girstmair Mod-3 & Zero-Axiom `[]` Coprime Kernel (Lean 4 `3/3`, `1` axiom-free `[]`, `0 Classical.choice`):** certifies reciprocity and mod-3 congruences over all coprime `c <= 14`.
  - **Exact 277-Pair Rational Dedekind Reciprocity & Girstmair Audit (`0/0/0`):** verifies `c*d*(S(d,c)+S(c,d)) = c^2+d^2+1-3cd`, `q | c`, and `3 nmid q => 3 | k` for all `c <= 30`.
