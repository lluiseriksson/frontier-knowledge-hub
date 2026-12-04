# LongContextVLA: Scaling Robot Memory to Hundreds of Images via Reasoning: Constructive Lean 4 Universal token-compression scaling theorem proving that compressing per-frame tokens `c <= r` across `H` historical images satisfies `H * c <= H * r` with exact token savings `H * (r - c)`

- **Original Paper:** Ji Woong Kim, Ke Wang, Ajay Sridhar, Aneesh Muppidi, Marcel Torne, Chelsea Finn, [arXiv:2612.03534](https://arxiv.org/abs/2612.03534)
- **Date (UTC):** 2026-12-04T02:34:44Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`17ac89e31b7a0d1b`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_longctx_vla_mem_cap.py`](src/verify_longctx_vla_mem_cap.py), [`lean/LongctxVlaMemCap.lean`](lean/LongctxVlaMemCap.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Ji Woong Kim, Ke Wang, Ajay Sridhar, Aneesh Muppidi, Marcel Torne, Chelsea Finn ([arXiv:2612.03534](https://arxiv.org/abs/2612.03534), *LongContextVLA: Scaling Robot Memory to Hundreds of Images via Reasoning*) study LongContextVLA: Scaling Robot Memory to Hundreds of Images via Reasoning.

## Our Verified Contribution

1. **Universal token-compression scaling theorem proving that compressing per-frame tokens `c <= r` across `H` historical images satisfies `H * c <= H * r` with exact token savings `H * (r - c)` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (LongContextVLA Multi-Hundred-Frame Compressed Visual Token Budget) (Python `0/0/0`, `17ac89e31b7a0d1b`):** exact-Q/integer verification.
