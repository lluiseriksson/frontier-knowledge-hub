# formal-papers-2026: Maximum Clique under Adversarial Uncertainty (Constructive Lean 4.36.0 Split)

- **Original Source:** Google DeepMind (formalizing Bomze-Faccio-Rinaldi-Spisso), [github:google-deepmind/formal-papers-2026/2601.05644](https://github.com/google-deepmind/formal-papers-2026/tree/main/arxiv/2601.05644)
- **Date (UTC):** 2026-12-08T04:03:12Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`13e4aca7e99d1d63`), Lean 4.36.0 `2/2` (`1` axiom-free `[]`, `0 Classical.choice`)
- **Files:** [`src/verify_gdm_adv_max_clique.py`](src/verify_gdm_adv_max_clique.py), [`lean/GdmAdvMaxClique.lean`](lean/GdmAdvMaxClique.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Work Attribution

Google DeepMind ([formal-papers-2026/2601.05644](https://github.com/google-deepmind/formal-papers-2026/tree/main/arxiv/2601.05644)) formalizes Immanuel Bomze, Chiara Faccio, Francesco Rinaldi, and Giovanni Spisso's min-max adversarial maximum clique framework in Lean 4.

## Our Verified Contribution

1. **Universal Min-Max Motzkin-Straus Partition (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Adversarial Maximum Clique Audit (Python `0/0/0`, `13e4aca7e99d1d63`):** exact-Q/integer verification.
