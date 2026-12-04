# DIDBridge: Dynamic and Verifiable Cross-Chain Identity Governance: Constructive Lean 4 Universal 2/3-Supermajority Duality proving that when cross-chain governance votes `nYes + nNo = nTot` pass a 2/3 supermajority (`2 * nTot <= 3 * nYes`), dissenting votes are strictly capped at `3 * nNo <= nTot`

- **Original Paper:** Jie Yin, Fuyi Wang, Yang Xiao, Qingqi Pei, Jianying Zhou, Jianfeng Ma, Chengjin Yang, [arXiv:2612.05454](https://arxiv.org/abs/2612.05454)
- **Date (UTC):** 2026-12-04T22:26:58Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`40a69c8209dfd83b`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_didbridge_xch.py`](src/verify_didbridge_xch.py), [`lean/DidbridgeXch.lean`](lean/DidbridgeXch.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Jie Yin, Fuyi Wang, Yang Xiao, Qingqi Pei, Jianying Zhou, Jianfeng Ma, Chengjin Yang ([arXiv:2612.05454](https://arxiv.org/abs/2612.05454), *DIDBridge: Dynamic and Verifiable Cross-Chain Identity Governance*) study DIDBridge: Dynamic and Verifiable Cross-Chain Identity Governance.

## Our Verified Contribution

1. **Universal 2/3-Supermajority Duality proving that when cross-chain governance votes `nYes + nNo = nTot` pass a 2/3 supermajority (`2 * nTot <= 3 * nYes`), dissenting votes are strictly capped at `3 * nNo <= nTot` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (DIDBridge Cross-Chain Governance 2/3-Supermajority Opposition Cap) (Python `0/0/0`, `40a69c8209dfd83b`):** exact-Q/integer verification.
