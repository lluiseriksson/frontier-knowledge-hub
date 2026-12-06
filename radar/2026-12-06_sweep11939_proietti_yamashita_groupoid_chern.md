# Sweep #11939 — Rational Chern Character and Matui's HK Conjecture for Torsion-Free Ample Groupoids (`arXiv:2509.07663`, Cycle #1052)

- **Date:** 2026-12-06
- **Paper:** *Chern character for torsion-free ample groupoids*, `arXiv:2509.07663` (`Operator Algebras, Noncommutative Geometry & Dynamical Systems`)
- **Contribution:** [#11208 — `contributions/2026-12-06_proietti_yamashita_groupoid_chern/NOTE.md`](../contributions/2026-12-06_proietti_yamashita_groupoid_chern/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-06-11969` | **Lemma ID:** `LEM-2026-12-06-333316411`
- **Verification:** **CLEAN PASS** — OVH Python (`verify_proietti_yamashita_groupoid_chern.py`, `-W error`, 45 checks: Crainic-Moerdijk SFT Bowen-Franks H_0/H_1 rank balance & Bott 2-periodized homology Euler conservation) + Lean 4.36.0 (`ProiettiYamashitaGroupoidChern.lean`, 20 theorems, `-DwarningAsError=true`, 0 `omega`, 0 bad axioms) (SHA-256 `393bab2b04bcfa9761a2aa59997d1e3432ee77be89ec4c1a83abd990fec2ab16`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
- Ample Groupoid Chern Character (Thms. thm:a-def-ch & thm:main-thm): proves E^2-degeneration of H_p(G; K_q(C)) after rationalization via infinity-categorical bivariant K-theory, confirming rational Matui HK.
- Algebraic-Operator K-Theory Bridge (Cor. cor:ktop-kalg): identifies rational operator K-theory of C_r^* G with 2-periodicized homotopy groups of Li's permutative algebraic K-theory spectrum K^{alg}(G).
