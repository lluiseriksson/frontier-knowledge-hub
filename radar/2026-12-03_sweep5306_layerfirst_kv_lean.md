# Sweep #5306 — Layer-first Prefix KV Cache Loading for Low-latency Inference on Huawei CloudMatrix: Constructive Lean 4 Universal Layer-Pipelined TTFT Dominance proving that when `L >= 2` Transformer layers overlap KV-load `tLoad >= 1` with layer compute `tComp` (`tLoad <= tComp`), pipelined TTFT `tLoad + L * tComp` strictly undercuts sequential load-then-compute `L * (tComp + tLoad)` (`arXiv:2612.05370`)

- **Date (UTC):** 2026-12-04T22:26:58Z
- **Original author(s):** Ruozhuo Gan, Yuedong Xu ([arXiv:2612.05370](https://arxiv.org/abs/2612.05370))
- **Contribution:** `contributions/2026-12-04_layerfirst-kv-lean` (#5142)
- **Verification:** Python `0/0/0` (`c70270511cf0a980`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Key verified results:**
  - **Universal Layer-Pipelined TTFT Dominance proving that when `L >= 2` Transformer layers overlap KV-load `tLoad >= 1` with layer compute `tComp` (`tLoad <= tComp`), pipelined TTFT `tLoad + L * tComp` strictly undercuts sequential load-then-compute `L * (tComp + tLoad)` (Lean 4 `2/2`, `0 Classical.choice`):** constructive formalization.
  - **Exact-Q Rational/Integer Audit (Layer-First Prefix KV-Cache Loading Pipelined TTFT Overlap Dominance) (`0/0/0`):** exact arithmetic audit (`c70270511cf0a980`).
