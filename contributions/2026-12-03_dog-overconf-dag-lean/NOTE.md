# DoG: Sniffing Out Overconfidence in LLM Agents via Post-hoc Trajectory Restructuring: Constructive Lean 4 Universal trajectory-restructuring depth bound proving whenever an agent execution contains `1 <= p` non-critical/parallel steps outside the dependency critical path `d`, restructuring into a DAG strictly compresses causal depth (`d < d + p`)

- **Original Paper:** Hyunjun Jeon, Dongha Lim, Kunwoong Kim, Daewon Choi, Jinwoo Shin, [arXiv:2612.03206](https://arxiv.org/abs/2612.03206)
- **Date (UTC):** 2026-12-04T04:51:16Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`d09de8fc263688a4`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_dog_overconf_dag.py`](src/verify_dog_overconf_dag.py), [`lean/DogOverconfDag.lean`](lean/DogOverconfDag.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Hyunjun Jeon, Dongha Lim, Kunwoong Kim, Daewon Choi, Jinwoo Shin ([arXiv:2612.03206](https://arxiv.org/abs/2612.03206), *DoG: Sniffing Out Overconfidence in LLM Agents via Post-hoc Trajectory Restructuring*) study DoG: Sniffing Out Overconfidence in LLM Agents via Post-hoc Trajectory Restructuring.

## Our Verified Contribution

1. **Universal trajectory-restructuring depth bound proving whenever an agent execution contains `1 <= p` non-critical/parallel steps outside the dependency critical path `d`, restructuring into a DAG strictly compresses causal depth (`d < d + p`) (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (DoG Post-Hoc Trajectory Dependency-DAG Depth Compression) (Python `0/0/0`, `d09de8fc263688a4`):** exact-Q/integer verification.
