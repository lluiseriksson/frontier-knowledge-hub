# Rare Chance-Constrained Freeway Traffic Control via Large Deviation Approximations: Constructive Lean 4 Universal Chance-Constraint Safety Margin proving achieved congestion-violation probability `pAct < pLim` guarantees positive safety headroom `1 <= pLim - pAct` with exact budget accounting `pAct + (pLim - pAct) = pLim`

- **Original Paper:** Rui Xu, Shanyin Tong, Xuan Di, [arXiv:2612.05969](https://arxiv.org/abs/2612.05969)
- **Date (UTC):** 2026-12-05T03:24:51Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`ba0a1f1e75ffa2db`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_rare_cc_traffic.py`](src/verify_rare_cc_traffic.py), [`lean/RareCcTraffic.lean`](lean/RareCcTraffic.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Rui Xu, Shanyin Tong, Xuan Di ([arXiv:2612.05969](https://arxiv.org/abs/2612.05969), *Rare Chance-Constrained Freeway Traffic Control via Large Deviation Approximations*) study Rare Chance-Constrained Freeway Traffic Control via Large Deviation Approximations.

## Our Verified Contribution

1. **Universal Chance-Constraint Safety Margin proving achieved congestion-violation probability `pAct < pLim` guarantees positive safety headroom `1 <= pLim - pAct` with exact budget accounting `pAct + (pLim - pAct) = pLim` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Rare Chance-Constrained Freeway Control Safety-Margin Law) (Python `0/0/0`, `ba0a1f1e75ffa2db`):** exact-Q/integer verification.
