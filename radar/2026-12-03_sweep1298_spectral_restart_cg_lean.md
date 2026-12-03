# Sweep #1298 — Spectral Restart Conjugate Gradient (HM-SCG): Constructive Lean 4 Universal Line-Search-Independent Sufficient Descent (g^T d <= -c*||g||^2 < 0), Armijo Telescoping Bound & Zero-Axiom [] Kernel (`arXiv:2612.02940`)

- **Date (UTC):** 2026-12-03T15:43:28Z
- **Original author(s):** Hassan Mohammad, Muhammad Sulaiman Muhammad, Kabir Mohammed, Hayoung Choi ([arXiv:2612.02940](https://arxiv.org/abs/2612.02940))
- **Contribution:** `contributions/2026-12-03_spectral-restart-cg-lean` (#1251)
- **Verification:** Python `0/0/0` (`4484449dfde2844b`), Lean 4.36.0 `3/3` (**`1` axiom-free `[]`**, `0 Classical.choice`)
- **Key verified results:**
  - **Universal HM-SCG Sufficient Descent & Armijo Telescoping Bound (Lean 4 `3/3`, `1` axiom-free `[]`):** proves strict descent independent of line search.
  - **Exact-Q Spectral-CG Audit (`0/0/0`):** verifies `g·d = -15 <= -25/4 < 0`.
