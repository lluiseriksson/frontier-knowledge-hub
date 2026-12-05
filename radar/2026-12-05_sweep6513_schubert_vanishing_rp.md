# Sweep #6513 — Schubert Vanishing in Probabilistic Poly-Time (`arXiv:2509.16467`, Cycle #481)

- **Date:** 2026-12-05
- **Paper:** *Vanishing of Schubert coefficients in probabilistic polynomial time*, `arXiv:2509.16467` (`math.CO / cs.CC`)
- **Contribution:** [#6300 — `contributions/2026-12-05_schubert_vanishing_rp/NOTE.md`](../contributions/2026-12-05_schubert_vanishing_rp/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-05-6538` | **Lemma ID:** `LEM-2026-12-05-333315841`
- **Verification:** **CLEAN PASS** — OVERALL: ALL PASS (python -W error, zero floats, 20 Lean thms, 0 sorry, 0 Classical.choice, 0 Quot.sound) (SHA-256 `1ef4428b55dbc5654a580efa12b3910889a769bd5f6dc9c1dbe013f8dc34e9c0`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
Constructed exact Fraction conjugations and verified all 125 SL_4 Example 6.1 vanishing trials (det=0 via explicit polynomial syzygy), Example 6.2 det=36, all 35 S_3 triples vs Demazure divided differences, and SO_7 Example 6.3 Cayley matrix (det=732 != 0).
Verified tight Schwartz-Zippel error bounds p_A = 3/2 n(n^2-1)+1 and p_{B,D} = 3 floor(m/2)^2 (2m+1)+1 < 1/3 error across n=2..30, m=4..60.
Caught 3 errata in VanishingSchub_RP_arxiv2.tex including line 2457 ('evaluate all x_i=0' instead of 1) and proved 20 zero-axiom Lean 4.36.0 theorems.
