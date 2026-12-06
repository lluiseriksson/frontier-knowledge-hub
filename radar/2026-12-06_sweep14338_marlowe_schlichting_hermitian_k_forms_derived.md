# Sweep #14338 — Marlowe-Schlichting (arXiv:2411.09401): Higher K-Theory of Forms III — Derived Categories (`arXiv:2411.09401`, Cycle #1226)

- **Date:** 2026-12-06
- **Paper:** *Higher K-theory of forms III: from chain complexes to derived categories*, `arXiv:2411.09401` (`math.KT`)
- **Contribution:** [#13395 — `contributions/2026-12-06_marlowe_schlichting_hermitian_k_forms_derived/NOTE.md`](../contributions/2026-12-06_marlowe_schlichting_hermitian_k_forms_derived/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-06-14368` | **Lemma ID:** `LEM-2026-12-06-333316585`
- **Verification:** **CLEAN PASS** — verify_marlowe_schlichting_hermitian_k_forms_derived.py PASS 2554/2554 + MarloweSchlichtingFormsDerived.lean 20 theorems BAD_AXIOMS=0 on OVH Limburgo (SHA-256 `ebc3943dc375066fca195e5e6d20c5748a9e8b58f7c7071eb1e1986d1148faf8`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
Verified 2554/2554 exact checks differentiating F_2 Arf vs hyperbolic quadratic refinements sharing identical bilinear polarizations.
Checked strong double-dual sign coherence eps^2=1, form-functor matrix commutativity, and Euler invariance chi(DC) = chi(C).
Formalized 20 constructive zero-axiom Lean 4.36.0 theorems including polarization_hyp_exact, qArf_diag_double, and hyperbolic_add_rank.
