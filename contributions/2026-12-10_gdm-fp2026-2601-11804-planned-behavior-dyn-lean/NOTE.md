# formal-papers-2026: Classification of dynamics for a two person model of planned behavior (Constructive Lean 4.36.0 Split)

- **Original Source:** Google DeepMind (formalizing Dadlani-McAlister et al.), [github:google-deepmind/formal-papers-2026/2601.11804](https://github.com/google-deepmind/formal-papers-2026/tree/main/arxiv/2601.11804)
- **Date (UTC):** 2026-12-10T20:03:37Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`73c2bce3a5d09aae`), Lean 4.36.0 `2/2` (`1` axiom-free `[]`, `0 Classical.choice`)
- **Files:** [`src/verify_gdm_planned_behavior_dyn.py`](src/verify_gdm_planned_behavior_dyn.py), [`lean/GdmPlannedBehaviorDyn.lean`](lean/GdmPlannedBehaviorDyn.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Work Attribution

Google DeepMind ([formal-papers-2026/2601.11804](https://github.com/google-deepmind/formal-papers-2026/tree/main/arxiv/2601.11804)) formalizes Dadlani, McAlister et al.'s dynamical phase portrait classification for a two-person planned behavior model in Lean 4.

## Our Verified Contribution

1. **Universal Coupled-Norm Equilibrium Basin Split (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive formalization.
2. **Exact-Q Planned Behavior Dynamics Audit (Python `0/0/0`, `73c2bce3a5d09aae`):** exact rational/integer audit.
