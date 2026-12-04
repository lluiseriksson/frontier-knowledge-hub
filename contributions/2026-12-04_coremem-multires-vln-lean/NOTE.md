# CoReMem: Coverage-Aware Multi-Resolution Spatial Memory for Vision-Language Navigation: Constructive Lean 4 Universal multi-resolution memory dominance proving coarsening `1 <= nCoarse` distant spatial blocks by factor `2 <= K` while keeping `nFine` local cells fine strictly shrinks memory relative to uniform fine grids (`nFine + nCoarse < nFine + nCoarse * K`)

- **Original Paper:** Han Zhou, Ruiqi Zeng, Lucy Jiao, Zhejia Wen, Jianya Guo, Tengteng Pan, [arXiv:2612.01187](https://arxiv.org/abs/2612.01187)
- **Date (UTC):** 2026-12-04T09:45:33Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`0ee0db8a4a7827f6`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_coremem_multires_vln.py`](src/verify_coremem_multires_vln.py), [`lean/CorememMultiresVln.lean`](lean/CorememMultiresVln.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Han Zhou, Ruiqi Zeng, Lucy Jiao, Zhejia Wen, Jianya Guo, Tengteng Pan ([arXiv:2612.01187](https://arxiv.org/abs/2612.01187), *CoReMem: Coverage-Aware Multi-Resolution Spatial Memory for Vision-Language Navigation*) study CoReMem: Coverage-Aware Multi-Resolution Spatial Memory for Vision-Language Navigation.

## Our Verified Contribution

1. **Universal multi-resolution memory dominance proving coarsening `1 <= nCoarse` distant spatial blocks by factor `2 <= K` while keeping `nFine` local cells fine strictly shrinks memory relative to uniform fine grids (`nFine + nCoarse < nFine + nCoarse * K`) (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (CoReMem Multi-Resolution Spatial-Memory Compression Dominance) (Python `0/0/0`, `0ee0db8a4a7827f6`):** exact-Q/integer verification.
