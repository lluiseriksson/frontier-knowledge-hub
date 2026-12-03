# Sweep #780 — Hyperkahler Fourfolds with b_2=23 Are of K3^[2] Type: Constructive Lean 4 Universal Salamon-Todd c_2^2 Law & Zero-Axiom [] BBF Lattice/Hodge Kernel (`arXiv:2612.04197`)

- **Date (UTC):** 2026-12-03T08:16:18Z
- **Original author(s):** Jie Fu, Shihao Wang & Zhiwei Zheng ([arXiv:2612.04197](https://arxiv.org/abs/2612.04197))
- **Contribution:** `contributions/2026-12-03_hyperkahler-b2-23-k3n-salamon-todd-bbf-lean` (#752)
- **Verification:** Python `0/0/0` (`f232a0a4d28994df`), Lean 4.36.0 `3/3` (**`2` axiom-free `[]`**, `0 Classical.choice`)
- **Key verified results:**
  - **Universal Salamon-Todd Chern Law & Double Zero-Axiom `[]` `K3^{[2]}` Kernel (Lean 4 `3/3`, `2` axiom-free `[]`, `0 Classical.choice`):** proves `c_2^2 = 736 + 4*b_2 - b_3` for all HK4s and certifies `b_4=276, chi=324, c_2^2=828, tau=156`.
  - **Exact BBF Lattice `U^3 + E_8(-1)^2 + <-2>` & Hodge Diamond Audit (`0/0/0`):** verifies rank 23, signature `(3,20)`, `|det|=2`, and exact `td_4=3` across all `b_2 in [3..23]`.
