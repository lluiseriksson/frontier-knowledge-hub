# Sweep #771 — Catalytic P Systems with One Catalyst Are Computationally Complete: Constructive Lean 4 Universal All-Step Catalyst Conservation, Exact Addition Register-Machine Correctness & Zero-Axiom [] Trace Kernel (`arXiv:2612.04280`)

- **Date (UTC):** 2026-12-03T08:16:17Z
- **Original author(s):** Petr Sosik ([arXiv:2612.04280](https://arxiv.org/abs/2612.04280))
- **Contribution:** `contributions/2026-12-03_catalytic-p-system-one-catalyst-conservation-and-add-lean` (#743)
- **Verification:** Python `0/0/0` (`f00b3fabbcd55a61`), Lean 4.36.0 `3/3` (**`1` axiom-free `[]`**, `0 Classical.choice`)
- **Key verified results:**
  - **Universal 1-Catalyst Conservation & All-`(x, y)` Register-Machine Correctness (Lean 4 `3/3`, `1` axiom-free `[]`, `0 Classical.choice`):** proves `#cat = 1` for all `t` and exact `2*(x+y)+2`-step halting.
  - **41-Run 1-Catalyst Add/Double/Multiply Multiset Audit (`0/0/0`):** verifies step-by-step `#c == 1` conservation across all runs.
