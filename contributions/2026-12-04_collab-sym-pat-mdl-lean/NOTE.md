# Collaborative AI agents uncover compact symbolic patterns in human behaviour: Constructive Lean 4 Universal MDL compression criterion proving whenever symbolic rule length plus residual code strictly beats raw behavior trace length (`lRule + lRes < lRaw`), net bit compression `lRaw - (lRule + lRes)` is strictly positive

- **Original Paper:** Qifei Li, Jiaxu Cui, Nachuan Xing, Yang Yu, Qipeng Wang, Weiting Liu, [arXiv:2612.01742](https://arxiv.org/abs/2612.01742)
- **Date (UTC):** 2026-12-04T09:44:51Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`a996091aa4f760d7`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_collab_sym_pat_mdl.py`](src/verify_collab_sym_pat_mdl.py), [`lean/CollabSymPatMdl.lean`](lean/CollabSymPatMdl.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Qifei Li, Jiaxu Cui, Nachuan Xing, Yang Yu, Qipeng Wang, Weiting Liu ([arXiv:2612.01742](https://arxiv.org/abs/2612.01742), *Collaborative AI agents uncover compact symbolic patterns in human behaviour*) study Collaborative AI agents uncover compact symbolic patterns in human behaviour.

## Our Verified Contribution

1. **Universal MDL compression criterion proving whenever symbolic rule length plus residual code strictly beats raw behavior trace length (`lRule + lRes < lRaw`), net bit compression `lRaw - (lRule + lRes)` is strictly positive (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Collaborative Symbolic-Pattern Minimum-Description-Length Gain) (Python `0/0/0`, `a996091aa4f760d7`):** exact-Q/integer verification.
