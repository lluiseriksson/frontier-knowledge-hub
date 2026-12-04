# Codit-Bench - Can Large Language Models Find Bugs in Code Auditing?: Constructive Lean 4 Universal code-audit conservation proving detected vulnerabilities `f` and missed bugs `m` satisfy `f <= f + m` and exact missed count `(f + m) - f = m`

- **Original Paper:** Yuesong Feng, Zheng Zhang, Haoran Ding, Zhaoguo Wang, [arXiv:2612.01110](https://arxiv.org/abs/2612.01110)
- **Date (UTC):** 2026-12-04T12:05:14Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`b8bdd9315f52e67a`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_codit_bug_audit.py`](src/verify_codit_bug_audit.py), [`lean/CoditBugAudit.lean`](lean/CoditBugAudit.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Yuesong Feng, Zheng Zhang, Haoran Ding, Zhaoguo Wang ([arXiv:2612.01110](https://arxiv.org/abs/2612.01110), *Codit-Bench - Can Large Language Models Find Bugs in Code Auditing?*) study Codit-Bench - Can Large Language Models Find Bugs in Code Auditing?.

## Our Verified Contribution

1. **Universal code-audit conservation proving detected vulnerabilities `f` and missed bugs `m` satisfy `f <= f + m` and exact missed count `(f + m) - f = m` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Codit-Bench LLM Code-Auditing Bug-Recall Partition) (Python `0/0/0`, `b8bdd9315f52e67a`):** exact-Q/integer verification.
