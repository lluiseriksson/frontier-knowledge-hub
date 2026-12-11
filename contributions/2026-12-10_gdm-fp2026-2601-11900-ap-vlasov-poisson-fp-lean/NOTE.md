# formal-papers-2026: Asymptotic-Preserving Low-Rank Vlasov-Poisson-Fokker-Planck Method (Constructive Lean 4.36.0 Split)

- **Original Source:** Google DeepMind (formalizing Zhang-Hu), [github:google-deepmind/formal-papers-2026/2601.11900](https://github.com/google-deepmind/formal-papers-2026/tree/main/arxiv/2601.11900)
- **Date (UTC):** 2026-12-11T04:41:27Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`586b1b058e9fb05c`), Lean 4.36.0 `2/2` (`1` axiom-free `[]`, `0 Classical.choice`)
- **Files:** [`src/verify_gdm_ap_vlasov_poisson_fp.py`](src/verify_gdm_ap_vlasov_poisson_fp.py), [`lean/GdmApVlasovPoissonFp.lean`](lean/GdmApVlasovPoissonFp.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Work Attribution

Google DeepMind ([formal-papers-2026/2601.11900](https://github.com/google-deepmind/formal-papers-2026/tree/main/arxiv/2601.11900)) formalizes Zhang and Hu's separable asymptotic-preserving dynamical low-rank scheme for the Vlasov-Poisson-Fokker-Planck system in Lean 4.

## Our Verified Contribution

1. **Universal Maxwellian-Projection Dynamical Low-Rank Split (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive formalization.
2. **Exact-Q Vlasov-Poisson-FP Audit (Python `0/0/0`, `586b1b058e9fb05c`):** exact rational/integer audit.
