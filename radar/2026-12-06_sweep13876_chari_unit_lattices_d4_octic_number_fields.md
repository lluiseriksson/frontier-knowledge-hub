# Sweep #13876 — Chari (arXiv:2611.31723): Unit Lattices of Totally Complex Non-CM D_4-Octic Number Fields (`arXiv:2611.31723`, Cycle #1209)

- **Date:** 2026-12-06
- **Paper:** *Unit Lattices of Totally Complex, non-CM $D_4$-Octic Number Fields*, `arXiv:2611.31723` (`math.NT`)
- **Contribution:** [#12963 — `contributions/2026-12-06_chari_unit_lattices_d4_octic_number_fields/NOTE.md`](../contributions/2026-12-06_chari_unit_lattices_d4_octic_number_fields/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-06-13906` | **Lemma ID:** `LEM-2026-12-06-333316568`
- **Verification:** **CLEAN PASS** — verify_chari_unit_lattices_d4_octic_number_fields.py PASS 90/90 + ChariUnitLatticesD4Octic.lean 20 theorems BAD_AXIOMS=0 on OVH Limburgo (SHA-256 `295cf3694b9616e51f71f9d8b710df17ae9c51189c4b16da6f513a6b1324d389`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
Enumerated all 48 signed permutation matrices B_3 in O_3(Z) to confirm exact stabilizer orders 48 (cubic I_3), 16 = |D_4 x Z/2Z| (non-CM D_4-octic diag(a,a,c)), and positive determinants (16/27, 1/2) on BCC/FCC shapes.
Verified exact symbolic quadratic Gram determinants det([[6E+2U, 12E],[12E, 24E]]) = 48*E*U and det([[4E+2U, 8E],[8E, 16E]]) = 32*E*U plus normalized ratios.
Formalized 20 constructive zero-axiom Lean 4.36.0 theorems proving Dirichlet rank gaps, D_4 x Z/2Z stabilizer invariance and non-cubic x-z breaking, BCC/FCC integer determinants, and exact regulator Gram determinant identities.
