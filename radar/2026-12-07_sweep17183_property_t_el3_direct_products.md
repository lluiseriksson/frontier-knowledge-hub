# Sweep #17183 — Property (T) Groups with Arbitrarily Long Direct Products (`arXiv:2612.06551`, Cycle #1401)

- **Date:** 2026-12-07
- **Paper:** *Property (T) groups with arbitrarily long direct product decompositions*, `arXiv:2612.06551` (`math.GR/math.OA`)
- **Contribution:** [#16071 — `contributions/2026-12-07_property_t_el3_direct_products/NOTE.md`](../contributions/2026-12-07_property_t_el3_direct_products/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-07-17213` | **Lemma ID:** `LEM-2026-12-07-333316760`
- **Verification:** **CLEAN PASS** — 46/46 exact F2 matrix eta(a,b), theta_i EL_3 monomorphism & Steinberg checks pass (SHA-256 `5bc3dba9e638b17d040fcd36d77418a8e0b1828633e2ed7c9a36df14781c642f`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
- Verified exact Cuntz/Leavitt orthogonal idempotents d_i = x_i y_i over F2 matrix rings with d_1+d_2=I and d_1 d_2 = 0, confirming eta(a,b)=x1 a y1 + x2 b y2 is a unital ring monomorphism (prop:ring-square).
- Verified Proposition prop:square EL_3 monomorphisms theta_i(g) = (1-d_i)I_3 + x_i g y_i preserve products and have commuting images theta_1(g) theta_2(h) = theta_2(h) theta_1(g).
- Verified exact Steinberg commutator relations [e_01(a), e_12(b)] = e_02(ab) in EL_3(M_m(F2)), plus 20 zero-axiom constructive Lean 4.36.0 theorems.
