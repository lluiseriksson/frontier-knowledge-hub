# formal-papers-2026: Distributed Online Convex Optimization with Nonseparable Costs (Constructive Lean 4.36.0 Split)

- **Original Source:** Google DeepMind (formalizing Pan-Lei-Zuo-Bian), [github:google-deepmind/formal-papers-2026/2602.10452](https://github.com/google-deepmind/formal-papers-2026/tree/main/arxiv/2602.10452)
- **Date (UTC):** 2026-12-17T12:46:40Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`c95d00ef19f35878`), Lean 4.36.0 `2/2` (`1` axiom-free `[]`, `0 Classical.choice`)
- **Files:** [`src/verify_gdm_dist_online_nonsep_opt.py`](src/verify_gdm_dist_online_nonsep_opt.py), [`lean/GdmDistOnlineNonsepOpt.lean`](lean/GdmDistOnlineNonsepOpt.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Work Attribution

Google DeepMind ([formal-papers-2026/2602.10452](https://github.com/google-deepmind/formal-papers-2026/tree/main/arxiv/2602.10452)) formalizes Pan, Lei, Zuo, and Bian's distributed online convex optimization with nonseparable costs and constraints in Lean 4.

## Our Verified Contribution

1. **Universal Distributed-Nonseparable Regret Split (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive formalization.
2. **Exact-Q Distributed Online Optimization Audit (Python `0/0/0`, `c95d00ef19f35878`):** exact rational/integer audit.
