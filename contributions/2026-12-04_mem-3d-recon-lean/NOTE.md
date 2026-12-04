# Memory Matters: A Diagnostic Memory Benchmark for Online 3D Reconstruction: Constructive Lean 4 Universal Streaming-Memory Eviction Bound proving positive evicted past frames `nEvict >= 1` under `nMem + nEvict = nStream` enforce `nMem < nStream`

- **Original Paper:** Zhipeng Du, Jan Eric Lenssen, Hakan Bilen, [arXiv:2612.04706](https://arxiv.org/abs/2612.04706)
- **Date (UTC):** 2026-12-04T18:58:57Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`c0010b3763fcd8ba`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_mem_3d_recon.py`](src/verify_mem_3d_recon.py), [`lean/Mem3dRecon.lean`](lean/Mem3dRecon.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Zhipeng Du, Jan Eric Lenssen, Hakan Bilen ([arXiv:2612.04706](https://arxiv.org/abs/2612.04706), *Memory Matters: A Diagnostic Memory Benchmark for Online 3D Reconstruction*) study Memory Matters: A Diagnostic Memory Benchmark for Online 3D Reconstruction.

## Our Verified Contribution

1. **Universal Streaming-Memory Eviction Bound proving positive evicted past frames `nEvict >= 1` under `nMem + nEvict = nStream` enforce `nMem < nStream` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Online 3D Reconstruction Bounded-Memory Frame-Retention Bound) (Python `0/0/0`, `c0010b3763fcd8ba`):** exact-Q/integer verification.
