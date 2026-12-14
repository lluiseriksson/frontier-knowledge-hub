# formal-papers-2026: Randomized Methods for Kernelized DMD (Constructive Lean 4.36.0 Split)

- **Original Source:** Google DeepMind (formalizing Peter Oehme), [github:google-deepmind/formal-papers-2026/2601.22867](https://github.com/google-deepmind/formal-papers-2026/tree/main/arxiv/2601.22867)
- **Date (UTC):** 2026-12-14T17:04:07Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`1541f89e808757ef`), Lean 4.36.0 `2/2` (`1` axiom-free `[]`, `0 Classical.choice`)
- **Files:** [`src/verify_gdm_randomized_kernel_dmd.py`](src/verify_gdm_randomized_kernel_dmd.py), [`lean/GdmRandomizedKernelDmd.lean`](lean/GdmRandomizedKernelDmd.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Work Attribution

Google DeepMind ([formal-papers-2026/2601.22867](https://github.com/google-deepmind/formal-papers-2026/tree/main/arxiv/2601.22867)) formalizes Peter Oehme's randomized methods for kernelized dynamic mode decomposition in Lean 4.

## Our Verified Contribution

1. **Universal Nystrom-Koopman Spectral Split (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive formalization.
2. **Exact-Q Randomized Kernelized DMD Audit (Python `0/0/0`, `1541f89e808757ef`):** exact rational/integer audit.
