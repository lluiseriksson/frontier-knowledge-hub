# DecoTrace: Reducing Topology Traces in LLM Multi-Agent Systems: Constructive Lean 4 Universal trace-pruning reduction proving removing `1 <= p <= E` redundant message-passing edges strictly shrinks the multi-agent execution trace (`E - p < E`)

- **Original Paper:** Junhui Chen, Yu Zhang, Lantian Li, Dong Wang, [arXiv:2612.01744](https://arxiv.org/abs/2612.01744)
- **Date (UTC):** 2026-12-04T09:44:51Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`b4565175c06af606`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_decotrace_topo_prune.py`](src/verify_decotrace_topo_prune.py), [`lean/DecotraceTopoPrune.lean`](lean/DecotraceTopoPrune.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Junhui Chen, Yu Zhang, Lantian Li, Dong Wang ([arXiv:2612.01744](https://arxiv.org/abs/2612.01744), *DecoTrace: Reducing Topology Traces in LLM Multi-Agent Systems*) study DecoTrace: Reducing Topology Traces in LLM Multi-Agent Systems.

## Our Verified Contribution

1. **Universal trace-pruning reduction proving removing `1 <= p <= E` redundant message-passing edges strictly shrinks the multi-agent execution trace (`E - p < E`) (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (DecoTrace Multi-Agent Topology-Trace Pruning Strict Reduction) (Python `0/0/0`, `b4565175c06af606`):** exact-Q/integer verification.
