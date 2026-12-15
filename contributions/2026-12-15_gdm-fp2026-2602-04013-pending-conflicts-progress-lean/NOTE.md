# formal-papers-2026: Pending Conflicts Make Progress Impossible (Constructive Lean 4.36.0 Split)

- **Original Source:** Google DeepMind (formalizing Kuznetsov-Sutra-Toyos-Marfurt), [github:google-deepmind/formal-papers-2026/2602.04013](https://github.com/google-deepmind/formal-papers-2026/tree/main/arxiv/2602.04013)
- **Date (UTC):** 2026-12-15T14:44:56Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`09a80ae3df3b9c31`), Lean 4.36.0 `2/2` (`1` axiom-free `[]`, `0 Classical.choice`)
- **Files:** [`src/verify_gdm_pending_conflicts_progress.py`](src/verify_gdm_pending_conflicts_progress.py), [`lean/GdmPendingConflictsProgress.lean`](lean/GdmPendingConflictsProgress.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Work Attribution

Google DeepMind ([formal-papers-2026/2602.04013](https://github.com/google-deepmind/formal-papers-2026/tree/main/arxiv/2602.04013)) formalizes Kuznetsov, Sutra, and Toyos-Marfurt's impossibility of progress under pending conflicts in Lean 4.

## Our Verified Contribution

1. **Universal Distributed-Liveness Conflict Split (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive formalization.
2. **Exact-Q Pending Conflicts Progress Audit (Python `0/0/0`, `09a80ae3df3b9c31`):** exact rational/integer audit.
