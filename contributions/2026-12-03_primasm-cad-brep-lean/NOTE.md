# PrimAsm: A Benchmark and Learning Framework for Primitive Geometric Constraint Prediction in CAD Assembly: Constructive Lean 4 Universal CAD constraint conservation proving partitioning `nTot = nCoinc + nConc` primitive B-Rep assembly relations into coincident and concentric pairs preserves exact complement counts (`nTot - nCoinc = nConc /\ nTot - nConc = nCoinc`)

- **Original Paper:** Zhen Xia, Shuai Zhao, Chenyang Du, Lin Luo, Zhaorui Xiang, Ziyue Zhu, [arXiv:2612.03120](https://arxiv.org/abs/2612.03120)
- **Date (UTC):** 2026-12-04T04:51:21Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`504eaca5d3fa6a75`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_primasm_cad_brep.py`](src/verify_primasm_cad_brep.py), [`lean/PrimasmCadBrep.lean`](lean/PrimasmCadBrep.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Zhen Xia, Shuai Zhao, Chenyang Du, Lin Luo, Zhaorui Xiang, Ziyue Zhu ([arXiv:2612.03120](https://arxiv.org/abs/2612.03120), *PrimAsm: A Benchmark and Learning Framework for Primitive Geometric Constraint Prediction in CAD Assembly*) study PrimAsm: A Benchmark and Learning Framework for Primitive Geometric Constraint Prediction in CAD Assembly.

## Our Verified Contribution

1. **Universal CAD constraint conservation proving partitioning `nTot = nCoinc + nConc` primitive B-Rep assembly relations into coincident and concentric pairs preserves exact complement counts (`nTot - nCoinc = nConc /\ nTot - nConc = nCoinc`) (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (PrimAsm B-Rep Primitive Geometric Constraint Partition Conservation) (Python `0/0/0`, `504eaca5d3fa6a75`):** exact-Q/integer verification.
