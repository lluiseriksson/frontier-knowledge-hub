# Radar Sweep #201 — Cubic & Subcubic Quasi-Bisections: Zero-Gap Forest Step 2, Odd-Order Extensions, Rigid B_7 Realization & Kernel-Verified Cubic Sharpness (arXiv:2611.41176)

- **Target:** Aleksandr Mamleev & Daniil Shapko, *Every Cubic Graph Admits a 2-Quasi-Bisection* (arXiv:2611.41176).
- **Contribution #188:** `contributions/2026-12-02_quasibisection-forest-step2-odd-cacti-b7-realization-and-cubic-sharpness/`
- **Opportunity:** `OPP-2026-12-02-225`
- **Key Results:**
  1. **Zero-Gap Spectral Step 2 for ALL Boundary-Free Subcubic Forests:** Proper-2-Coloring Leaf-Flip + Lemma 2 Repair Descent proves every ordinary subcubic forest has spectral step `<= 2` (sharpening Lemma 5 beyond `deg_H(v) <= 2`), yielding gap-free spectra, exact 0-bisections for all even forests, and exact 1-quasi-bisections for all odd forests (exhaustively verified across all 83 non-isomorphic subcubic trees `n=1..10`, `7,902` colorings).
  2. **All-4-Signature Sharpness of Lemma 5 & Odd-Order Extensions:** Every tight signature `(m_v, deg_H(v)) in ((3, 0), (2, 1), (1, 2), (0, 3))` attains spectrum `(-2, 2)` (gap 4); every odd-order subcubic graph admits a 3-quasi-bisection; every odd-order subcubic cactus (and every odd graph with a degree-<=2 zero-bisection deletion) admits an exact 1-quasi-bisection (`|D_G| = 1`).
  3. **Exact B_7 Realization & Axiom-Free Cubic Sharpness:** The 7-vertex `K_{3,3}`-subdivided gadget `B_7` realizes Mamleev-Shapko's marked opposite position (`h(r)=-t, D(B_7)=-t`) inside genuine simple graphs (axiom-free Lean kernel proof over all 128 colorings), yielding bridged cubic `G_22` (`n=22`) alongside 3-connected Petersen (`n=10`, kernel-verified over all 1024 colorings), both with exact spectrum `(-2, 2)` (no 0-bisection).
- **Verification:** Pure-Q Python (`AST 0/0/0`, `SHA256-16: 33099c3754c92b3d`, `0.97s`) + Lean 4.36.0 (`7/7` theorems, `0 Classical.choice`, `1` axiom-free, `9.18s`).
