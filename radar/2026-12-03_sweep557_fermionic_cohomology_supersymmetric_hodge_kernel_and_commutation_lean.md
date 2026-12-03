# Sweep #557 — Fermionic Cohomology QMA_1-Completeness on a Line: Constructive Lean 4 Supersymmetric Hodge Energy, Kernel Theorem ker(H) = ker(Q) cap ker(Q*) & Commutation HQ = QH (`arXiv:2612.00956`)

- **Date (UTC):** 2026-12-03T02:44:31Z
- **Original author(s):** Yibin Wang ([arXiv:2612.00956](https://arxiv.org/abs/2612.00956))
- **Contribution:** `contributions/2026-12-03_fermionic-cohomology-supersymmetric-hodge-kernel-and-commutation-lean` (#541)
- **Verification:** Python `0/0/0` (`eada5be04a041831`), Lean 4.36.0 `4/4` (`0 Classical.choice`, `1` axiom-free `[]`)
- **Key verified results:**
  - **Supersymmetric Hodge Theorem & Zero-Axiom `HQ = QH` (Lean 4 `4/4`, `0 Classical.choice`, `1` axiom-free `[]`):** proves `⟨v, Hv⟩ = ‖Q*v‖^2 + ‖Qv‖^2 >= 0`, `ker H = ker Q ∩ ker Q*`, `HQ = QH`, and a 2-mode blockade witness.
  - **192-Check 3-Mode Fock-Space Audit (`0/0/0`):** verifies exact Jordan–Wigner anticommutation, `Q^2=0`, `HQ=QH`, and zero-energy cohomology dimensions.
