# When Does a GPU Shorten All-Pairs Genome Comparison? End-to-End Modelling and Scaling with cuDDL: Constructive Lean 4 Universal O(N)-vs-O(N^2) Critical-Path Crossover Equivalence (2*c1 < c2*(N - 1))

- **Original Paper:** Tim Dortmann, Markus Vieth, Bertil Schmidt, [arXiv:2612.02693](https://arxiv.org/abs/2612.02693)
- **Date (UTC):** 2026-12-03T17:03:50Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`7134ed7cc8189719`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_cuddl_genome_crossover.py`](src/verify_cuddl_genome_crossover.py), [`lean/CuddlGenomeCrossover.lean`](lean/CuddlGenomeCrossover.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Tim Dortmann, Markus Vieth, Bertil Schmidt ([arXiv:2612.02693](https://arxiv.org/abs/2612.02693), *When Does a GPU Shorten All-Pairs Genome Comparison? End-to-End Modelling and Scaling with cuDDL*) model end-to-end CPU gzip inflation vs GPU all-pairs genome comparison to pinpoint when GPU offload shortens wall time.

## Our Verified Contribution

1. **Universal O(N)-vs-O(N^2) Critical-Path Crossover Equivalence (2*c1 < c2*(N - 1)) (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Critical-Path Crossover Threshold Audit (Python `0/0/0`, `7134ed7cc8189719`):** exact-Q/integer verification.
