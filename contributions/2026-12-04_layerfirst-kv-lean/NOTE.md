# Layer-first Prefix KV Cache Loading for Low-latency Inference on Huawei CloudMatrix: Constructive Lean 4 Universal Layer-Pipelined TTFT Dominance proving that when `L >= 2` Transformer layers overlap KV-load `tLoad >= 1` with layer compute `tComp` (`tLoad <= tComp`), pipelined TTFT `tLoad + L * tComp` strictly undercuts sequential load-then-compute `L * (tComp + tLoad)`

- **Original Paper:** Ruozhuo Gan, Yuedong Xu, [arXiv:2612.05370](https://arxiv.org/abs/2612.05370)
- **Date (UTC):** 2026-12-04T22:26:58Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`c70270511cf0a980`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_layerfirst_kv.py`](src/verify_layerfirst_kv.py), [`lean/LayerfirstKv.lean`](lean/LayerfirstKv.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Ruozhuo Gan, Yuedong Xu ([arXiv:2612.05370](https://arxiv.org/abs/2612.05370), *Layer-first Prefix KV Cache Loading for Low-latency Inference on Huawei CloudMatrix*) study Layer-first Prefix KV Cache Loading for Low-latency Inference on Huawei CloudMatrix.

## Our Verified Contribution

1. **Universal Layer-Pipelined TTFT Dominance proving that when `L >= 2` Transformer layers overlap KV-load `tLoad >= 1` with layer compute `tComp` (`tLoad <= tComp`), pipelined TTFT `tLoad + L * tComp` strictly undercuts sequential load-then-compute `L * (tComp + tLoad)` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Layer-First Prefix KV-Cache Loading Pipelined TTFT Overlap Dominance) (Python `0/0/0`, `c70270511cf0a980`):** exact-Q/integer verification.
