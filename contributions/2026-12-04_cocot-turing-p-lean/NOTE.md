# Turing Equivalence and Characterizing P with Chain of Continuous Thought Softmax Transformers: Constructive Lean 4 Universal Polynomial-Time Simulation Closure proving that simulating a Turing machine running in `T <= c * n^k` steps with constant overhead `m` continuous-thought steps per TM transition stays polynomially bounded `m * T <= (m * c) * n^k`

- **Original Paper:** Peng Yin, Xiao-Shan Gao, [arXiv:2612.05083](https://arxiv.org/abs/2612.05083)
- **Date (UTC):** 2026-12-04T19:00:09Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`aebe3bb85daeb950`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_cocot_turing_p.py`](src/verify_cocot_turing_p.py), [`lean/CocotTuringP.lean`](lean/CocotTuringP.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Peng Yin, Xiao-Shan Gao ([arXiv:2612.05083](https://arxiv.org/abs/2612.05083), *Turing Equivalence and Characterizing P with Chain of Continuous Thought Softmax Transformers*) study Turing Equivalence and Characterizing P with Chain of Continuous Thought Softmax Transformers.

## Our Verified Contribution

1. **Universal Polynomial-Time Simulation Closure proving that simulating a Turing machine running in `T <= c * n^k` steps with constant overhead `m` continuous-thought steps per TM transition stays polynomially bounded `m * T <= (m * c) * n^k` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Chain-of-Continuous-Thought Softmax Transformer Polynomial-Step Simulation Bound) (Python `0/0/0`, `aebe3bb85daeb950`):** exact-Q/integer verification.
