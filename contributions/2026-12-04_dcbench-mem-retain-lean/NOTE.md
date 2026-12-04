# DC-Bench: Does Agent Memory Keep What Decisions Depend On?: Constructive Lean 4 Universal decision-critical retention proving any memory eviction dropping `1 <= f` decision-critical facts strictly lowers retained recall below `k + f` (`k < k + f`)

- **Original Paper:** Leon Oks, Kelvin Li, Wei Lin, Dhruv Pendharkar, Leonid Karlinsky, Trevor Darrell, [arXiv:2612.01503](https://arxiv.org/abs/2612.01503)
- **Date (UTC):** 2026-12-04T09:45:10Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`83f5d940ef5962ae`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_dcbench_mem_retain.py`](src/verify_dcbench_mem_retain.py), [`lean/DcbenchMemRetain.lean`](lean/DcbenchMemRetain.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Leon Oks, Kelvin Li, Wei Lin, Dhruv Pendharkar, Leonid Karlinsky, Trevor Darrell ([arXiv:2612.01503](https://arxiv.org/abs/2612.01503), *DC-Bench: Does Agent Memory Keep What Decisions Depend On?*) study DC-Bench: Does Agent Memory Keep What Decisions Depend On?.

## Our Verified Contribution

1. **Universal decision-critical retention proving any memory eviction dropping `1 <= f` decision-critical facts strictly lowers retained recall below `k + f` (`k < k + f`) (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (DC-Bench Decision-Critical Agent-Memory Retention Partition) (Python `0/0/0`, `83f5d940ef5962ae`):** exact-Q/integer verification.
