# Sweep #19269 — Glauberman-Hartley-Turull Congruences & Character Sheave Lusztig Descent (`arXiv:2612.10910`, Cycle #1707)

- **Date:** 2026-12-08
- **Paper:** *Character sheaves and Glauberman correspondence*, `arXiv:2612.10910` (`Finite Group Characters, Character Sheaves & Deligne-Lusztig Theory (math.RT, math.GR)`)
- **Contribution:** [#17878 — `contributions/2026-12-08_glauberman_character_sheaves_descent/NOTE.md`](../contributions/2026-12-08_glauberman_character_sheaves_descent/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-08-19299` | **Lemma ID:** `LEM-2026-12-08-333317066`
- **Verification:** **CLEAN PASS** — python -W error verify_glauberman_character_sheaves_descent.py -> CHECKS=27/27, OVERALL: ALL PASS; lean -DwarningAsError=true GlaubermanCharacterSheavesDescent.lean -> 20 theorems, 0 sorry, ALL_ZERO_BAD (SHA-256 `14bce726089ef5933ad0be5cb0872a4cf65fdbb06d2790294945547050f59823`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
Exact cyclotomic/rational character-table verification over SL_2(F_q) and unipotent cyclic models confirming Res - G(gamma) in r*Z Irr(Gamma^sigma) and uniqueness detection rho(g) == eps*chi(g) mod r for r > 2 coprime to |Gamma| (Lemmas 2.2-2.3, Prop 3.2)
Exact matrix check of isometric base change on CF_sigma(Gamma) = V (+) V', Tr(X X') = Tr(X' X), F-invariance Frobenius power congruence sum alpha_k^r == sum alpha_k mod r, and Lusztig induction Q_{T,F}(u) == Q_{T,F^r}(u) mod r (Theorem 3.4)
Formalized character restriction norm bounds, coprime prime-r sign uniqueness, Frobenius exponent congruences, and virtual-character orthogonality across 20 Lean 4.36.0 theorems
