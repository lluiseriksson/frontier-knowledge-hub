# Policy Learning via Active Preference Collection with Applications to AI Prompt Routing: Constructive Lean 4 Universal Active-Query Split proving total routing prompts `nTot` divided into actively queried human/oracle labels `nAct` and cheaply routed unqueried trajectories `1 <= nPas` (`nAct + nPas = nTot`) satisfies `nAct < nTot` and `nTot - nAct = nPas`.

- **Original Paper:** Subhrajyoty Roy, Zhimei Ren, Mengxin Yu, [arXiv:2611.37600](https://arxiv.org/abs/2611.37600)
- **Date (UTC):** 2026-12-05T06:45:36Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`5bea154de6ed4982`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_act_pref_route.py`](src/verify_act_pref_route.py), [`lean/ActPrefRoute.lean`](lean/ActPrefRoute.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Subhrajyoty Roy, Zhimei Ren, Mengxin Yu ([arXiv:2611.37600](https://arxiv.org/abs/2611.37600), *Policy Learning via Active Preference Collection with Applications to AI Prompt Routing*) study Policy Learning via Active Preference Collection with Applications to AI Prompt Routing.

## Our Verified Contribution

1. **Universal Active-Query Split proving total routing prompts `nTot` divided into actively queried human/oracle labels `nAct` and cheaply routed unqueried trajectories `1 <= nPas` (`nAct + nPas = nTot`) satisfies `nAct < nTot` and `nTot - nAct = nPas`. (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Active Preference Prompt-Routing Queried-vs-Deferred Budget Partition Identity) (Python `0/0/0`, `5bea154de6ed4982`):** exact-Q/integer verification.
