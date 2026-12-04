# DISSENT: Breaking False Consensus in Multi-Agent Debate via Evidence-Grounded Adaptive Control: Constructive Lean 4 Universal evidence-grounded stopping soundness proving DISSENT never halts on ungrounded false consensus (`evidence = false => stop = false`) and halts iff both consensus and evidence hold

- **Original Paper:** Chuyi Kong, Wenya Xie, Yiming Wu, Wei Gao, Jing Ma, [arXiv:2612.03780](https://arxiv.org/abs/2612.03780)
- **Date (UTC):** 2026-12-04T02:34:10Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`6ffcd3ea3ad5249c`), Lean 4.36.0 `3/3` (`0 Classical.choice`)
- **Files:** [`src/verify_dissent_false_cons.py`](src/verify_dissent_false_cons.py), [`lean/DissentFalseCons.lean`](lean/DissentFalseCons.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Chuyi Kong, Wenya Xie, Yiming Wu, Wei Gao, Jing Ma ([arXiv:2612.03780](https://arxiv.org/abs/2612.03780), *DISSENT: Breaking False Consensus in Multi-Agent Debate via Evidence-Grounded Adaptive Control*) study DISSENT: Breaking False Consensus in Multi-Agent Debate via Evidence-Grounded Adaptive Control.

## Our Verified Contribution

1. **Universal evidence-grounded stopping soundness proving DISSENT never halts on ungrounded false consensus (`evidence = false => stop = false`) and halts iff both consensus and evidence hold (Lean 4 `3/3`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (DISSENT Evidence-Grounded Debate Termination Soundness) (Python `0/0/0`, `6ffcd3ea3ad5249c`):** exact-Q/integer verification.
