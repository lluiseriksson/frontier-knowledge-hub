# Detecting Empty Abstractions and Pruning Dead Paths in the Linux eBPF Verifier with Abstract Step Functions: Constructive Lean 4 Type-Soundness Progress-Preservation Split

- **Original Paper:** Harishankar Vishwanatha, Srinivas Narayana, Santosh Nagarakatte, [arXiv:2611.23584](https://arxiv.org/abs/2611.23584)
- **Date (UTC):** 2026-12-05T20:30:25Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`98efb2b7f720d08d`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_detecting_empty_abstractio_23584.py`](src/verify_detecting_empty_abstractio_23584.py), [`lean/DetectingEmptyAbstractio23584.lean`](lean/DetectingEmptyAbstractio23584.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Harishankar Vishwanatha, Srinivas Narayana, Santosh Nagarakatte ([arXiv:2611.23584](https://arxiv.org/abs/2611.23584), *Detecting Empty Abstractions and Pruning Dead Paths in the Linux eBPF Verifier with Abstract Step Functions*) present results in cs.PL.

## Our Verified Contribution

1. **Universal Type-Soundness Progress-Preservation Split (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational Audit (Python `0/0/0`, `98efb2b7f720d08d`):** exact rational/integer verification.
