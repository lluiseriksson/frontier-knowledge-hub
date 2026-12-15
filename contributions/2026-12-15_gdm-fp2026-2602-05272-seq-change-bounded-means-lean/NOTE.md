# formal-papers-2026: Optimal Sequential Change Detection for Bounded Means (Constructive Lean 4.36.0 Split)

- **Original Source:** Google DeepMind (formalizing Ram-Ramdas), [github:google-deepmind/formal-papers-2026/2602.05272](https://github.com/google-deepmind/formal-papers-2026/tree/main/arxiv/2602.05272)
- **Date (UTC):** 2026-12-15T23:33:01Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`ad30fbaee2a9f75a`), Lean 4.36.0 `2/2` (`1` axiom-free `[]`, `0 Classical.choice`)
- **Files:** [`src/verify_gdm_seq_change_bounded_means.py`](src/verify_gdm_seq_change_bounded_means.py), [`lean/GdmSeqChangeBoundedMeans.lean`](lean/GdmSeqChangeBoundedMeans.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Work Attribution

Google DeepMind ([formal-papers-2026/2602.05272](https://github.com/google-deepmind/formal-papers-2026/tree/main/arxiv/2602.05272)) formalizes Ram and Ramdas's asymptotically optimal sequential change detection for bounded means in Lean 4.

## Our Verified Contribution

1. **Universal E-Detector Detection-Delay Split (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive formalization.
2. **Exact-Q Sequential Change Bounded Means Audit (Python `0/0/0`, `ad30fbaee2a9f75a`):** exact rational/integer audit.
