# Sweep #5325 — What Do Code Judges Add Beyond Public Tests and Generator Priors?: Constructive Lean 4 Universal Public-vs-Hidden Test Decomposition proving candidate programs passing public tests `nPub = nTrue + nFalsePub` inside total samples `nPub + nPubFail = nTot` enforce `nTrue + nFalsePub + nPubFail = nTot ∧ nTrue <= nPub` (`arXiv:2612.05399`)

- **Date (UTC):** 2026-12-04T22:26:58Z
- **Original author(s):** Taleb Alhajji, Yonghong He ([arXiv:2612.05399](https://arxiv.org/abs/2612.05399))
- **Contribution:** `contributions/2026-12-04_code-judges-add-lean` (#5161)
- **Verification:** Python `0/0/0` (`fab52231b141c7e1`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Key verified results:**
  - **Universal Public-vs-Hidden Test Decomposition proving candidate programs passing public tests `nPub = nTrue + nFalsePub` inside total samples `nPub + nPubFail = nTot` enforce `nTrue + nFalsePub + nPubFail = nTot ∧ nTrue <= nPub` (Lean 4 `2/2`, `0 Classical.choice`):** constructive formalization.
  - **Exact-Q Rational/Integer Audit (Code-Judge Discrimination Over Public-Test Passers Decomposition) (`0/0/0`):** exact arithmetic audit (`fab52231b141c7e1`).
