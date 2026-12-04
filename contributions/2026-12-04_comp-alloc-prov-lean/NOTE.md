# Compute Allocation Under Model-Provider Competition: Constructive Lean 4 Universal Training-vs-Inference Compute Partition proving positive training and inference allocations `cTrain + cInfer = cCap` each strictly bound below provider capacity `cCap`

- **Original Paper:** Tori Qiu, Meena Jagadeesan, Benjamin Laufer, Hoda Heidari, [arXiv:2612.04374](https://arxiv.org/abs/2612.04374)
- **Date (UTC):** 2026-12-04T18:58:11Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`8a4a4c9e90dd1549`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_comp_alloc_prov.py`](src/verify_comp_alloc_prov.py), [`lean/CompAllocProv.lean`](lean/CompAllocProv.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Tori Qiu, Meena Jagadeesan, Benjamin Laufer, Hoda Heidari ([arXiv:2612.04374](https://arxiv.org/abs/2612.04374), *Compute Allocation Under Model-Provider Competition*) study Compute Allocation Under Model-Provider Competition.

## Our Verified Contribution

1. **Universal Training-vs-Inference Compute Partition proving positive training and inference allocations `cTrain + cInfer = cCap` each strictly bound below provider capacity `cCap` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Model-Provider Competition Compute-Budget Allocation Conservation) (Python `0/0/0`, `8a4a4c9e90dd1549`):** exact-Q/integer verification.
