# CrossDID: Privacy-preserving and Accountable Cross-chain Decentralized Identity Management with Proactive Committees: Constructive Lean 4 Universal BFT Quorum-Intersection Safety proving that in a `3*f + 1` proactive identity committee with two quorums of size `q >= 2*f + 1`, their overlap `2*q - (3*f + 1)` contains at least `f + 1` nodes—strictly exceeding the `f` Byzantine fault bound

- **Original Paper:** Jie Yin, Fuyi Wang, Yang Xiao, Qingqi Pei, Lichuan Ma, Bowen Zhao, Jianfeng Ma, Jianying Zhou, [arXiv:2612.05445](https://arxiv.org/abs/2612.05445)
- **Date (UTC):** 2026-12-04T22:26:58Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`1398bd3ee3660957`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_crossdid_proact.py`](src/verify_crossdid_proact.py), [`lean/CrossdidProact.lean`](lean/CrossdidProact.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Jie Yin, Fuyi Wang, Yang Xiao, Qingqi Pei, Lichuan Ma, Bowen Zhao, Jianfeng Ma, Jianying Zhou ([arXiv:2612.05445](https://arxiv.org/abs/2612.05445), *CrossDID: Privacy-preserving and Accountable Cross-chain Decentralized Identity Management with Proactive Committees*) study CrossDID: Privacy-preserving and Accountable Cross-chain Decentralized Identity Management with Proactive Committees.

## Our Verified Contribution

1. **Universal BFT Quorum-Intersection Safety proving that in a `3*f + 1` proactive identity committee with two quorums of size `q >= 2*f + 1`, their overlap `2*q - (3*f + 1)` contains at least `f + 1` nodes—strictly exceeding the `f` Byzantine fault bound (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (CrossDID Proactive Byzantine-Committee Quorum-Intersection Honesty Bound) (Python `0/0/0`, `1398bd3ee3660957`):** exact-Q/integer verification.
