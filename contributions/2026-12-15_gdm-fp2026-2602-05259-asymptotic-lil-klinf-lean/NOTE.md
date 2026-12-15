# formal-papers-2026: Asymptotic LIL for KL_inf (Constructive Lean 4.36.0 Split)

- **Original Source:** Google DeepMind (formalizing Ram-Ramdas), [github:google-deepmind/formal-papers-2026/2602.05259](https://github.com/google-deepmind/formal-papers-2026/tree/main/arxiv/2602.05259)
- **Date (UTC):** 2026-12-15T23:33:01Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`fb5ba94f56016a6e`), Lean 4.36.0 `2/2` (`1` axiom-free `[]`, `0 Classical.choice`)
- **Files:** [`src/verify_gdm_asymptotic_lil_klinf.py`](src/verify_gdm_asymptotic_lil_klinf.py), [`lean/GdmAsymptoticLilKlinf.lean`](lean/GdmAsymptoticLilKlinf.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Work Attribution

Google DeepMind ([formal-papers-2026/2602.05259](https://github.com/google-deepmind/formal-papers-2026/tree/main/arxiv/2602.05259)) formalizes Ram and Ramdas's asymptotic law of the iterated logarithm for KL_inf in Lean 4.

## Our Verified Contribution

1. **Universal Nonparametric-Martingale LIL Split (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive formalization.
2. **Exact-Q Asymptotic LIL KL_inf Audit (Python `0/0/0`, `fb5ba94f56016a6e`):** exact rational/integer audit.
