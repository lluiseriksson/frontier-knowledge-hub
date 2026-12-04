# Sweep #4860 — Memory Matters: A Diagnostic Memory Benchmark for Online 3D Reconstruction: Constructive Lean 4 Universal Streaming-Memory Eviction Bound proving positive evicted past frames `nEvict >= 1` under `nMem + nEvict = nStream` enforce `nMem < nStream` (`arXiv:2612.04706`)

- **Date (UTC):** 2026-12-04T18:58:57Z
- **Original author(s):** Zhipeng Du, Jan Eric Lenssen, Hakan Bilen ([arXiv:2612.04706](https://arxiv.org/abs/2612.04706))
- **Contribution:** `contributions/2026-12-04_mem-3d-recon-lean` (#4714)
- **Verification:** Python `0/0/0` (`c0010b3763fcd8ba`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Key verified results:**
  - **Universal Streaming-Memory Eviction Bound proving positive evicted past frames `nEvict >= 1` under `nMem + nEvict = nStream` enforce `nMem < nStream` (Lean 4 `2/2`, `0 Classical.choice`):** constructive formalization.
  - **Exact-Q Rational/Integer Audit (Online 3D Reconstruction Bounded-Memory Frame-Retention Bound) (`0/0/0`):** exact arithmetic audit (`c0010b3763fcd8ba`).
