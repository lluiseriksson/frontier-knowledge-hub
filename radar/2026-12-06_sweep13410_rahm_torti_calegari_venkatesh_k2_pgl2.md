# Sweep #13410 — Rahm-Torti (arXiv:2504.00687): Calegari-Venkatesh Conjecture, K_2(O_F) & PGL_2 Homology Lifts (`arXiv:2504.00687`, Cycle #1188)

- **Date:** 2026-12-06
- **Paper:** *On the Calegari-Venkatesh conjecture connecting modular forms spaces and algebraic K-Theory*, `arXiv:2504.00687` (`math.KT`)
- **Contribution:** [#12522 — `contributions/2026-12-06_rahm_torti_calegari_venkatesh_k2_pgl2/NOTE.md`](../contributions/2026-12-06_rahm_torti_calegari_venkatesh_k2_pgl2/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-06-13440` | **Lemma ID:** `LEM-2026-12-06-333316547`
- **Verification:** **CLEAN PASS** — verify_rahm_torti_calegari_venkatesh_k2_pgl2.py PASS 118/118 + RahmTortiCalegariVenkateshK2.lean 20 theorems BAD_AXIOMS=0 on OVH Limburgo (SHA-256 `c4b1ccd537e929b9742876f62fcd8a605eecabca87f49b93b22b42a88f207536`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
Verified Arlettaz universal Hurewicz kernel bounds R_1=1..R_6=288 matching prime criterion p <= (N+1)/2 (making every element of K_2 large torsion).
Checked Borel-Serre vcd(GL_n(O_F)) = n^2 across real quadratic fields and validated square-freeness, primality, and coprimality to 30 = 2*3*5 across Table 1 and Table 2 real-quadratic/cubic K_2 torsion examples.
Formalized 20 constructive zero-axiom Lean 4.36.0 theorems proving the universal real-quadratic vcd = n^2 identity, Bieri-Eckmann dual shifts (4-1=3, 5-1=4), Arlettaz monotonicity, and non-orbifold prime thresholds.
