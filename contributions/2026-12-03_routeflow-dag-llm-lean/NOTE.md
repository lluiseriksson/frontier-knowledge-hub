# Dependency-Aware Task Decomposition and Parallel Multi-LLM Execution on Serverless Workflows: Constructive Lean 4 Universal Parallel Branch Makespan Strict Dominance (max(a,b) < a + b) & DAG Critical-Path Bound

- **Original Paper:** Jackson Beem, Amine Barrak, [arXiv:2612.00386](https://arxiv.org/abs/2612.00386)
- **Date (UTC):** 2026-12-03T17:03:47Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`47c55fc38c221811`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_routeflow_dag_llm.py`](src/verify_routeflow_dag_llm.py), [`lean/RouteflowDagLlm.lean`](lean/RouteflowDagLlm.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Jackson Beem, Amine Barrak ([arXiv:2612.00386](https://arxiv.org/abs/2612.00386), *Dependency-Aware Task Decomposition and Parallel Multi-LLM Execution on Serverless Workflows*) execute decomposed LLM subtasks concurrently across heterogeneous models in a serverless DAG, slashing sequential critical-path latency.

## Our Verified Contribution

1. **Universal Parallel Branch Makespan Strict Dominance (max(a,b) < a + b) & DAG Critical-Path Bound (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Serverless DAG Makespan vs Sequential Chain Audit (Python `0/0/0`, `47c55fc38c221811`):** exact-Q/integer verification.
