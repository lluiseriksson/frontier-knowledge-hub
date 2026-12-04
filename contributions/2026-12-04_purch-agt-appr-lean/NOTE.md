# When the Price Matches but the Order Changes: How Purchase Agents Use Buyer Approval: Constructive Lean 4 Universal Buyer-Approval Integrity Separation proving price equality alone (`pApp = pOrd`) does NOT certify order authenticity whenever item identity mutates (`idApp ≠ idOrd`): `¬ (pApp = pOrd ∧ idApp = idOrd)`

- **Original Paper:** Shengwei You, Aditya Joshi, Andrey Kuehlkamp, Jarek Nabrzyski, [arXiv:2612.05226](https://arxiv.org/abs/2612.05226)
- **Date (UTC):** 2026-12-04T19:00:38Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`e9969ead75429856`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_purch_agt_appr.py`](src/verify_purch_agt_appr.py), [`lean/PurchAgtAppr.lean`](lean/PurchAgtAppr.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Shengwei You, Aditya Joshi, Andrey Kuehlkamp, Jarek Nabrzyski ([arXiv:2612.05226](https://arxiv.org/abs/2612.05226), *When the Price Matches but the Order Changes: How Purchase Agents Use Buyer Approval*) study When the Price Matches but the Order Changes: How Purchase Agents Use Buyer Approval.

## Our Verified Contribution

1. **Universal Buyer-Approval Integrity Separation proving price equality alone (`pApp = pOrd`) does NOT certify order authenticity whenever item identity mutates (`idApp ≠ idOrd`): `¬ (pApp = pOrd ∧ idApp = idOrd)` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Purchase-Agent Buyer-Approval Joint Price-and-Item Integrity Criterion) (Python `0/0/0`, `e9969ead75429856`):** exact-Q/integer verification.
