# PheromoneLM: Causal Ridge Memory and Higher-Order Binding for Fixed-State Language Modeling: Constructive Lean 4 Universal fixed-state memory dominance proving maintaining a constant-size ridge-memory state `1 <= S` uses strictly less memory than linear-growing context caches for any sequence length `2 <= T` (`S < T * S`)

- **Original Paper:** Xingcheng Fu, Xianjun Chen, Zhihao Li, [arXiv:2612.00773](https://arxiv.org/abs/2612.00773)
- **Date (UTC):** 2026-12-04T12:05:44Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`1e4fbc7dedbf781d`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_pheromonelm_fixed.py`](src/verify_pheromonelm_fixed.py), [`lean/PheromonelmFixed.lean`](lean/PheromonelmFixed.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Xingcheng Fu, Xianjun Chen, Zhihao Li ([arXiv:2612.00773](https://arxiv.org/abs/2612.00773), *PheromoneLM: Causal Ridge Memory and Higher-Order Binding for Fixed-State Language Modeling*) study PheromoneLM: Causal Ridge Memory and Higher-Order Binding for Fixed-State Language Modeling.

## Our Verified Contribution

1. **Universal fixed-state memory dominance proving maintaining a constant-size ridge-memory state `1 <= S` uses strictly less memory than linear-growing context caches for any sequence length `2 <= T` (`S < T * S`) (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (PheromoneLM Fixed-State Causal-Ridge Memory Dominance) (Python `0/0/0`, `1e4fbc7dedbf781d`):** exact-Q/integer verification.
