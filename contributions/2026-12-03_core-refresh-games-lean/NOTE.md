# CoRe Cooperative Refresh Games for Visual Manipulation: Constructive Lean 4 Universal List-Induction Discounted-Horizon Cost Dominance, Zero-Axiom [] Greedy Reference-Relative Selection & 4-Step Kernel

- **Original Paper:** Mingyu Ma, Zejian Kang, Xiangru Huang, Wenzhong Li, [arXiv:2612.01459](https://arxiv.org/abs/2612.01459)
- **Date (UTC):** 2026-12-03T15:43:29Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`02b3083988192938`), Lean 4.36.0 `3/3` (**`2` axiom-free `[]`**, `0 Classical.choice`)
- **Files:** [`src/verify_core_refresh_games.py`](src/verify_core_refresh_games.py), [`lean/CoreRefreshGames.lean`](lean/CoreRefreshGames.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Mingyu Ma, Zejian Kang, Xiangru Huang, and Wenzhong Li ([arXiv:2612.01459](https://arxiv.org/abs/2612.01459), *CoRe: Cooperative Refresh Games for Contact-Rich Visual Manipulation*) prove reference-relative packet-refresh selection guarantees expected discounted cost no greater than the reference policy.

## Our Verified Contribution

1. **Universal List-Induction Discounted-Horizon Cost Dominance (`(∀ t, 0 <= w_t ∧ cCore_t <= cRef_t) -> discCost Core <= discCost Ref`), Zero-Axiom `[]` Greedy Reference-Relative Selection (`Q a* <= Q a_ref`) & Zero-Axiom `[]` Kernel (Lean 4 `3/3`, `2` axiom-free `[]`, `0 Classical.choice`):** proves discounted policy dominance.
2. **Exact-Q 4-Step `gamma = 9/10` Discounted Cost Audit (Python `0/0/0`):** checks `J_core <= J_ref`.
