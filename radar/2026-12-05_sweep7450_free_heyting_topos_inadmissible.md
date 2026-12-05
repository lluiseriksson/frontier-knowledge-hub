# Sweep #7450 — A Note on the Topos-Inadmissibility of Free Heyting Algebras (`arXiv:2611.28247`, Cycle #538)

- **Date:** 2026-12-05
- **Paper:** *A Note on the Topos-Inadmissibility of Free Heyting Algebras*, `arXiv:2611.28247` (`math.LO`)
- **Contribution:** [#7188 — `contributions/2026-12-05_free_heyting_topos_inadmissible/NOTE.md`](../contributions/2026-12-05_free_heyting_topos_inadmissible/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-05-7475` | **Lemma ID:** `LEM-2026-12-05-333315898`
- **Verification:** **CLEAN PASS** — OVERALL: ALL PASS (python -W error, zero floats, 20 Lean thms, 0 sorry, 0 Classical.choice, 0 Quot.sound) (SHA-256 `e25b97fe7830e39cced272e5397e13caf103f8e0531c8e9bd00a1e099ead1cfc`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
Verified across 5 finite Heyting algebras & RN4 truncations (2,421 zero-float checks) Heyting laws, Sierpinski cone locality & join preservation iff top coprime, Prop 6 slice identities, Prop 7 f_c surjectivity & KM lower bounds, and Aczel slash characterizations.
Audited nottif.tex (1,303 lines), verifying every categorical slice argument, f_c construction, and Appendix A minimal-size structural induction while noting minor TeX slips (lines 379, 542).
Proved 20 constructive zero-axiom Lean 4.36.0 theorems (0 sorry, 0 Classical.choice, 0 Quot.sound) bringing cumulative total to 9,720.
