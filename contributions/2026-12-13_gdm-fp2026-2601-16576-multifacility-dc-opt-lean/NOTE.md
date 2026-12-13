# formal-papers-2026: Regularized Multifacility Location via DC Optimization (Constructive Lean 4.36.0 Split)

- **Original Source:** Google DeepMind (formalizing Geremew-Long-Nam), [github:google-deepmind/formal-papers-2026/2601.16576](https://github.com/google-deepmind/formal-papers-2026/tree/main/arxiv/2601.16576)
- **Date (UTC):** 2026-12-13T14:07:21Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`e7626d8ae5df057f`), Lean 4.36.0 `2/2` (`1` axiom-free `[]`, `0 Classical.choice`)
- **Files:** [`src/verify_gdm_multifacility_dc_opt.py`](src/verify_gdm_multifacility_dc_opt.py), [`lean/GdmMultifacilityDcOpt.lean`](lean/GdmMultifacilityDcOpt.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Work Attribution

Google DeepMind ([formal-papers-2026/2601.16576](https://github.com/google-deepmind/formal-papers-2026/tree/main/arxiv/2601.16576)) formalizes Geremew, Long, and Nam's difference-of-convex multifacility location solver in Lean 4.

## Our Verified Contribution

1. **Universal Difference-of-Convex Facility Split (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive formalization.
2. **Exact-Q Multifacility DC Optimization Audit (Python `0/0/0`, `e7626d8ae5df057f`):** exact rational/integer audit.
