# GAPMem: Boundary-First Graph-Constrained Preference Memory Formation for Personalized LLM Agents: Constructive Lean 4 Universal Preference-Graph Pruning Conservation proving boundary-consistent preference edges `eKeep` plus conflicting pruned edges `ePrune` (`eKeep + ePrune = eRaw`) enforce `eKeep <= eRaw ∧ eRaw - eKeep = ePrune`

- **Original Paper:** Tao Yu, Deliang Wen, Ke Sun, Yu Wang, [arXiv:2612.05422](https://arxiv.org/abs/2612.05422)
- **Date (UTC):** 2026-12-04T22:26:58Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`d1c120a930f8a900`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_gapmem_pref_gr.py`](src/verify_gapmem_pref_gr.py), [`lean/GapmemPrefGr.lean`](lean/GapmemPrefGr.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Tao Yu, Deliang Wen, Ke Sun, Yu Wang ([arXiv:2612.05422](https://arxiv.org/abs/2612.05422), *GAPMem: Boundary-First Graph-Constrained Preference Memory Formation for Personalized LLM Agents*) study GAPMem: Boundary-First Graph-Constrained Preference Memory Formation for Personalized LLM Agents.

## Our Verified Contribution

1. **Universal Preference-Graph Pruning Conservation proving boundary-consistent preference edges `eKeep` plus conflicting pruned edges `ePrune` (`eKeep + ePrune = eRaw`) enforce `eKeep <= eRaw ∧ eRaw - eKeep = ePrune` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (GAPMem Boundary-First Preference-Memory Graph Edge Conservation) (Python `0/0/0`, `d1c120a930f8a900`):** exact-Q/integer verification.
