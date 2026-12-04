# AdaOPD: Multi-Turn Adaptive On-Policy Distillation of LLM Agents with Prefix Replay: Constructive Lean 4 Universal Prefix-Replay Token Savings proving positive cached prefix tokens `nPref >= 1` under `nSuf + nPref = nFull` guarantee suffix generation strictly below full rollout `nSuf < nFull`

- **Original Paper:** Xiaolin Zhou, Jinbo Liu, Zheng Luo, Xiyang Hu, [arXiv:2612.00078](https://arxiv.org/abs/2612.00078)
- **Date (UTC):** 2026-12-04T12:06:32Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`84054091c4eb3799`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_adaopd_pref_rep.py`](src/verify_adaopd_pref_rep.py), [`lean/AdaopdPrefRep.lean`](lean/AdaopdPrefRep.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Xiaolin Zhou, Jinbo Liu, Zheng Luo, Xiyang Hu ([arXiv:2612.00078](https://arxiv.org/abs/2612.00078), *AdaOPD: Multi-Turn Adaptive On-Policy Distillation of LLM Agents with Prefix Replay*) study AdaOPD: Multi-Turn Adaptive On-Policy Distillation of LLM Agents with Prefix Replay.

## Our Verified Contribution

1. **Universal Prefix-Replay Token Savings proving positive cached prefix tokens `nPref >= 1` under `nSuf + nPref = nFull` guarantee suffix generation strictly below full rollout `nSuf < nFull` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (AdaOPD Multi-Turn Prefix-Replay Compute Savings Bound) (Python `0/0/0`, `84054091c4eb3799`):** exact-Q/integer verification.
