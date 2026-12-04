# Sweep #5156 — When the Price Matches but the Order Changes: How Purchase Agents Use Buyer Approval: Constructive Lean 4 Universal Buyer-Approval Integrity Separation proving price equality alone (`pApp = pOrd`) does NOT certify order authenticity whenever item identity mutates (`idApp ≠ idOrd`): `¬ (pApp = pOrd ∧ idApp = idOrd)` (`arXiv:2612.05226`)

- **Date (UTC):** 2026-12-04T19:00:38Z
- **Original author(s):** Shengwei You, Aditya Joshi, Andrey Kuehlkamp, Jarek Nabrzyski ([arXiv:2612.05226](https://arxiv.org/abs/2612.05226))
- **Contribution:** `contributions/2026-12-04_purch-agt-appr-lean` (#5010)
- **Verification:** Python `0/0/0` (`e9969ead75429856`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Key verified results:**
  - **Universal Buyer-Approval Integrity Separation proving price equality alone (`pApp = pOrd`) does NOT certify order authenticity whenever item identity mutates (`idApp ≠ idOrd`): `¬ (pApp = pOrd ∧ idApp = idOrd)` (Lean 4 `2/2`, `0 Classical.choice`):** constructive formalization.
  - **Exact-Q Rational/Integer Audit (Purchase-Agent Buyer-Approval Joint Price-and-Item Integrity Criterion) (`0/0/0`):** exact arithmetic audit (`e9969ead75429856`).
