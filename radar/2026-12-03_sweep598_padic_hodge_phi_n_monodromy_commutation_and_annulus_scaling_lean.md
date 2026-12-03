# Sweep #598 — p-adic Hodge Theory Semistable Reduction & Monodromy: Zero-Axiom Lean 4 (phi, N)-Module Commutation N^k phi^m = p^{km} phi^m N^k, Eigenvalue Distinctness & Annulus Scaling (`arXiv:2612.02411`)

- **Date (UTC):** 2026-12-03T03:40:20Z
- **Original author(s):** Heng Du ([arXiv:2612.02411](https://arxiv.org/abs/2612.02411))
- **Contribution:** `contributions/2026-12-03_padic-hodge-phi-n-monodromy-commutation-and-annulus-scaling-lean` (#582)
- **Verification:** Python `0/0/0` (`fc2b02bc4af1c80e`), Lean 4.36.0 `4/4` (`1` axiom-free `[]`, `0 Classical.choice`)
- **Key verified results:**
  - **`(phi, N)`-Module Monodromy Commutation `N^k phi^m = p^{km} phi^m N^k` & Nilpotency Engine (Lean 4 `4/4`, `1` axiom-free `[]`, `0 Classical.choice`):** proves doubly-iterated commutation, prime-power eigenvalue separation forcing monodromy nilpotency, and Kummer annulus scaling.
  - **360-Check Explicit Matrix `(phi, N)`-Module Audit (`0/0/0`):** verifies `d = 2..5`, `p in {2,3,5,7,11}` realizations, exact nilpotency `N^d = 0`, and 48 annulus checks.
