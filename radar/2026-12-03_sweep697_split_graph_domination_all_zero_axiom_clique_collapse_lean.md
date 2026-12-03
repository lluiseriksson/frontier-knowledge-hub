# Sweep #697 — Domination & Variants on Split Graphs: All-Zero-Axiom [] Lean 4 Universal Collapse gamma = gamma_c = gamma_cl & gamma_t = max(2, gamma) + 40-Graph Brute-Force Audit (`arXiv:2612.03983`)

- **Date (UTC):** 2026-12-03T05:43:58Z
- **Original author(s):** Suchanda Roy & Ramesh Hariharasubramanian ([arXiv:2612.03983](https://arxiv.org/abs/2612.03983))
- **Contribution:** `contributions/2026-12-03_split-graph-domination-all-zero-axiom-clique-collapse-lean` (#679)
- **Verification:** Python `0/0/0` (`6eceff0a458ce83c`), Lean 4.36.0 `3/3` (**ALL 3 axiom-free `[]`**, `0 Classical.choice`)
- **Key verified results:**
  - **ALL-ZERO-AXIOM `[]` Universal Split-Graph Domination Collapse (Lean 4 `3/3`, ALL 3 axiom-free `[]`, `0 Classical.choice`):** proves `N[v] <= N[u]`, projection into `K` (`gamma = gamma_c = gamma_cl`), and `|D'| >= 2 -> total` (`gamma_t = max(2, gamma)`).
  - **40-Graph Exhaustive Brute-Force Domination-Variant Audit (`0/0/0`):** verifies exact equality `gamma == gamma_c == gamma_cl` and `gamma_t == max(2, gamma)` across 40 connected split graphs.
