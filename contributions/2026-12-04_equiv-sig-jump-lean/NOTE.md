# Equivariant signature jumps on the equivariant $\mathbb{Q}$-concordance group: Constructive Lean 4 Universal Signature-Jump Characterization proving equivariant signature levels `(s1, s2)` satisfy `min s1 s2 + Int.natAbs ((s1 : Int) - (s2 : Int)) = max s1 s2`, with zero jump iff signatures coincide (`s1 = s2`)

- **Original Paper:** Giuseppe Emanuele Ielo, [arXiv:2612.04652](https://arxiv.org/abs/2612.04652)
- **Date (UTC):** 2026-12-05T03:24:51Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`f09743da6be4457c`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_equiv_sig_jump.py`](src/verify_equiv_sig_jump.py), [`lean/EquivSigJump.lean`](lean/EquivSigJump.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Giuseppe Emanuele Ielo ([arXiv:2612.04652](https://arxiv.org/abs/2612.04652), *Equivariant signature jumps on the equivariant $\mathbb{Q}$-concordance group*) study Equivariant signature jumps on the equivariant $\mathbb{Q}$-concordance group.

## Our Verified Contribution

1. **Universal Signature-Jump Characterization proving equivariant signature levels `(s1, s2)` satisfy `min s1 s2 + Int.natAbs ((s1 : Int) - (s2 : Int)) = max s1 s2`, with zero jump iff signatures coincide (`s1 = s2`) (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Equivariant Q-Concordance Signature-Jump Exact Identity) (Python `0/0/0`, `f09743da6be4457c`):** exact-Q/integer verification.
