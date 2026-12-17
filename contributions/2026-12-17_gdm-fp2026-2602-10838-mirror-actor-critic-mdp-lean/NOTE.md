# formal-papers-2026: Mirror Descent Actor-Critic for Entropy Regularised MDPs (Constructive Lean 4.36.0 Split)

- **Original Source:** Google DeepMind (formalizing Zorba-Siska-Szpruch), [github:google-deepmind/formal-papers-2026/2602.10838](https://github.com/google-deepmind/formal-papers-2026/tree/main/arxiv/2602.10838)
- **Date (UTC):** 2026-12-17T15:53:12Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`13d05478cdcadfeb`), Lean 4.36.0 `2/2` (`1` axiom-free `[]`, `0 Classical.choice`)
- **Files:** [`src/verify_gdm_mirror_actor_critic_mdp.py`](src/verify_gdm_mirror_actor_critic_mdp.py), [`lean/GdmMirrorActorCriticMdp.lean`](lean/GdmMirrorActorCriticMdp.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Work Attribution

Google DeepMind ([formal-papers-2026/2602.10838](https://github.com/google-deepmind/formal-papers-2026/tree/main/arxiv/2602.10838)) formalizes Zorba, Siska, and Szpruch's mirror descent actor-critic stability and convergence for entropy regularised MDPs in Lean 4.

## Our Verified Contribution

1. **Universal Entropy-Regularised Mirror-Descent Split (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive formalization.
2. **Exact-Q Mirror Descent Actor-Critic Audit (Python `0/0/0`, `13d05478cdcadfeb`):** exact rational/integer audit.
