# Sweep #13868 — Mirzaii-Ramos-Verissimo (arXiv:2503.12190): H_2(SL_2(Z[1/n]), Z) Structure via spcd(n, 2730) (`arXiv:2503.12190`, Cycle #1201)

- **Date:** 2026-12-06
- **Paper:** *The second integral homology of ${\rm SL}_2(\mathbb{Z}[1/n])$*, `arXiv:2503.12190` (`math.KT`)
- **Contribution:** [#12955 — `contributions/2026-12-06_mirzaii_ramos_verissimo_h2_sl2_inverted_n/NOTE.md`](../contributions/2026-12-06_mirzaii_ramos_verissimo_h2_sl2_inverted_n/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-06-13898` | **Lemma ID:** `LEM-2026-12-06-333316560`
- **Verification:** **CLEAN PASS** — verify_mirzaii_ramos_verissimo_h2_sl2_inverted_n.py PASS 4262/4262 + MirzaiiRamosVerissimoH2SL2.lean 20 theorems BAD_AXIOMS=0 on OVH Limburgo (SHA-256 `01302df3a5c10e2b120e71208757d3388b5456cc4ac8c8ade94332f1a29ea9c2`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
Verified Adem-Naffah rank-1 genus-0 condition r_p = 1 iff p in {2, 3, 5, 7, 13} (product 2730) and torsion orders dividing 6 across all primes p < 500.
Checked H_1(SL_2(Z[1/n]), Z) abelianization orders {1, 3, 4, 12} and Theorem A torsion conservation + Z/4 splitting across square-free subsets of the first 12 primes.
Formalized 20 constructive zero-axiom Lean 4.36.0 theorems proving Adem-Naffah rank formulas mod 12, H_1 divisibility, spcd-5/13 torsion conservation, and gcd(2, (q-1)/2) = 1 when q == 3 mod 4.
