# Beyond Equivalence: Task-Level Verification Unlocks Architectural Optimizations by LLM Agents: Constructive Lean 4 Universal task-level RTL throughput-gain theorem (`TP = W / C`, `W > 0`, `0 < C_opt < C_ref`)

- **Original Paper:** Felix Arnold, Ryan Amaudruz, Renzo Andri, Lukas Cavigelli, [arXiv:2612.01783](https://arxiv.org/abs/2612.01783)
- **Date (UTC):** 2026-12-03T22:41:23Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`97de1aebef9619fe`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_rtl_task_speedup.py`](src/verify_rtl_task_speedup.py), [`lean/RtlTaskSpeedup.lean`](lean/RtlTaskSpeedup.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Felix Arnold, Ryan Amaudruz, Renzo Andri, Lukas Cavigelli ([arXiv:2612.01783](https://arxiv.org/abs/2612.01783), *Beyond Equivalence: Task-Level Verification Unlocks Architectural Optimizations by LLM Agents*) study Beyond Equivalence: Task-Level Verification Unlocks Architectural Optimizations by LLM Agents.

## Our Verified Contribution

1. **Universal task-level RTL throughput-gain theorem (`TP = W / C`, `W > 0`, `0 < C_opt < C_ref`) (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Task-Level RTL Verification & Architectural Optimization: Throughput Speedup Law) (Python `0/0/0`, `97de1aebef9619fe`):** exact-Q/integer verification.
