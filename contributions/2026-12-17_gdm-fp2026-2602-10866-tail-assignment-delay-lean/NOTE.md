# formal-papers-2026: Managing Delay in Tail Assignment via Stochastic Routing (Constructive Lean 4.36.0 Split)

- **Original Source:** Google DeepMind (formalizing Baty-Parmentier), [github:google-deepmind/formal-papers-2026/2602.10866](https://github.com/google-deepmind/formal-papers-2026/tree/main/arxiv/2602.10866)
- **Date (UTC):** 2026-12-17T15:53:12Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`04d7ceb31db8796e`), Lean 4.36.0 `2/2` (`1` axiom-free `[]`, `0 Classical.choice`)
- **Files:** [`src/verify_gdm_tail_assignment_delay.py`](src/verify_gdm_tail_assignment_delay.py), [`lean/GdmTailAssignmentDelay.lean`](lean/GdmTailAssignmentDelay.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Work Attribution

Google DeepMind ([formal-papers-2026/2602.10866](https://github.com/google-deepmind/formal-papers-2026/tree/main/arxiv/2602.10866)) formalizes Baty and Parmentier's stochastic routing for delay management in tail assignment at Air France in Lean 4.

## Our Verified Contribution

1. **Universal Stochastic-Routing Turn-Time Split (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive formalization.
2. **Exact-Q Tail Assignment Stochastic Routing Audit (Python `0/0/0`, `04d7ceb31db8796e`):** exact rational/integer audit.
