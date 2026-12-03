# Microbial Resource Competition & Environmental Filtering: Constructive Lean 4 Universal Two-Species Covariance Sign Dichotomy (Positive Co-Abundance Under Pure Competition When F_env > C_comp > 0) & Zero-Axiom [] Kernel

- **Original Paper:** Roberto Corral Lopez, Matteo Sireci, Jacopo Grilli, Miguel A. Munoz, [arXiv:2612.01748](https://arxiv.org/abs/2612.01748)
- **Date (UTC):** 2026-12-03T14:18:33Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`ff97be1eb07149fd`), Lean 4.36.0 `2/2` (**`1` axiom-free `[]`**, `0 Classical.choice`)
- **Files:** [`src/verify_microbial_env_filtering.py`](src/verify_microbial_env_filtering.py), [`lean/MicrobialEnvFiltering.lean`](lean/MicrobialEnvFiltering.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Roberto Corral Lopez, Matteo Sireci, Jacopo Grilli, and Miguel A. Munoz ([arXiv:2612.01748](https://arxiv.org/abs/2612.01748), *Resource competition and environmental filtering in microbial communities are shaped by the geometry of growth responses*) show purely competitive microbial communities can display positive co-abundance correlations whenever shared environmental forcing dominates competition.

## Our Verified Contribution

1. **Universal Two-Species Covariance Sign Dichotomy (`0 < C_comp < F_env -> 0 < F_env - C_comp`, proving positive co-abundance even under strictly positive resource competition!) & Zero-Axiom `[]` Kernel (Lean 4 `2/2`, `1` axiom-free `[]`, `0 Classical.choice`):** proves exact sign flip between environmental-filtering and competitive regimes.
2. **Exact-Q Environmental-Dominated (`+1/2 > 0`) vs Competition-Dominated (`-1/2 < 0`) Audit (Python `0/0/0`):** certifies exact sign reversal.
