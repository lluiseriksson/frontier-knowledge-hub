# formal-papers-2026: Energy-Aware Routing to Large Reasoning Models (Constructive Lean 4.36.0 Compute Split)

- **Original Source:** Google DeepMind (formalizing Ellis-Mohr-Hartman-Varshney), [github:google-deepmind/formal-papers-2026/2601.00823](https://github.com/google-deepmind/formal-papers-2026/tree/main/arxiv/2601.00823)
- **Date (UTC):** 2026-12-06T12:58:25Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`3faca134d5553d21`), Lean 4.36.0 `2/2` (**`1` axiom-free `[]`**, `0 Classical.choice`)
- **Files:** [`src/verify_gdm_energy_lrm_routing.py`](src/verify_gdm_energy_lrm_routing.py), [`lean/GdmEnergyLrmRouting.lean`](lean/GdmEnergyLrmRouting.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Work Attribution

Google DeepMind ([formal-papers-2026/2601.00823](https://github.com/google-deepmind/formal-papers-2026/tree/main/arxiv/2601.00823)) formalizes Ellis-Mohr, Hartman, and Varshney's energy-aware routing to large reasoning models in Lean 4.

## Our Verified Contribution

1. **Universal Pareto Compute-Energy Conservation (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q LRM Routing Joule Budget Audit (Python `0/0/0`, `3faca134d5553d21`):** exact-Q/integer verification.
