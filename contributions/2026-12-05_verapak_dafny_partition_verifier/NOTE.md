# Cycle #550 — Proving Termination and Correctness of the Partitioning Engine in the VeRAPAk Neural Network Verifier

- **arXiv:** [`2611.40489`](https://arxiv.org/abs/2611.40489) ([cs.LO] / [cs.LG] / [cs.SE])
- **Authors:** Mason Davis, Yongxi Sha, Bennett DenBleyker, Wen Li, Zhen Zhang (Utah State University)
- **Domain:** Formal Verification of Neural Network Verifiers / Dafny / Contract-Aware Fuzzing
- **Slug:** `verapak_dafny_partition_verifier`

## Paper Summary & Audit Notes

Davis et al. formally model and verify the core $N$-dimensional hyperbox partitioning engine (`hierarchicalDimensionRefinement`, `~100` core / `~400` annotated Dafny LOC, verified by Z3 in `2m08s` on i7-14700K) of the modular **VeRAPAk** neural network verifier, coupled with an Atheris contract-aware fuzzer across `100,000` iterations:

1. **Exponential Worklist Termination Metric (`Thm. 1`, `Fig. 3–4`):**
   - Because Dafny `real` boundaries have infinite precision, naive volume reduction would not terminate; pairing each region with finite IEEE-754 budget `splits_left : nat` (upper bound $K = \lceil \log_d(W_0 / \delta_{\min}) \rceil$ per dimension, total $N \times K$) enables weighted fuel `ItemWeight(fuel, base) = base^fuel` with `weight_base := d^M + 1 > d^M`.
   - Replacing one popped region (`fuel + 1`) with $d^M$ subdivided children (`fuel`) strictly shrinks `TotalWeight` because $d^M \cdot (d^M + 1)^{\text{fuel}} < (d^M + 1)^{\text{fuel}+1}$.
2. **N-Dimensional Geometric Soundness (`Thm. 2–3`, `Fig. 6`):**
   - `hierarchicalDimensionRefinement` along $M \le N$ dimensions with divisor $d > 0$ produces $|V| = d^M$ valid subregions (`ValidRegion`), contained inside parent (`IsContained`), pairwise volume-disjoint ($\exists k,\, r_1.\mathrm{high}[k] \le r_2.\mathrm{low}[k] \lor r_2.\mathrm{high}[k] \le r_1.\mathrm{low}[k]$), and exactly preserving total volume ($\sum \mathrm{Vol}(r_i) = \mathrm{Vol}(R)$).
3. **SMT Scalability Strategies & Dual Semantic-Gap Validation (`Sec. 5–7`):**
   - Uses flattened 1D `NDArray` (`seq<real>`) instead of nested sequences, `{:opaque}` `GetSplitOffset` with scoped `reveal` + `MulNonnegative` lemmas for nonlinear real arithmetic, `ghost var parentMap` explicit witnessing (avoiding quadratic existential quantifiers), and `{:axiom}` contracts for NumPy `argsort` validated at runtime across `100,000` mutations (`< 20%` mean 1D IoU over `10,000` pairs; MNIST `1,568`-dim boundary PCA `50%/90%/99% -> 532/1283/1537` dims, zero violations).
4. **Audit Nuances Identified in Text (`Sec. 3.1` & `Sec. 6 / App. 2`):**
   - **Tolerance discrepancy:** `Sec. 6` (l. 643) states $A_{tol} = 10^{-5}$ while `App. 2` (l. 755) gives $A_{tol} = 10^{-7}$.
   - **IEEE-754 ULP granularity:** `Thm. 1` cites subnormal $\delta_{\min} = 2^{-149}$ universally, though float32 spacing scales as $\mathrm{ulp}(x) \approx |x| \cdot 2^{-23} \gg 2^{-149}$ away from zero (leaving a larger integer split bound than `K` tight near large coordinates, still terminating cleanly in finite fuel).

## Verification Artifacts

- [`VerapakDafnyPartitionVerifier.lean`](VerapakDafnyPartitionVerifier.lean): 20 constructive theorems in Lean 4.36.0 (`-DwarningAsError=true`, `#print axioms` audited cleanly: `0 sorry`, `0 Classical.choice`, `0 Quot.sound`).
- [`verify_verapak_dafny_partition_verifier.py`](verify_verapak_dafny_partition_verifier.py): Pure-stdlib exact `Fraction` verifier (`python3 -W error`, zero floats) testing exhaustive $N$-dim `hierarchicalDimensionRefinement` partitioning ($d^M$ cardinality, exact telescoping volume conservation, zero interior pairwise overlap, strict containment, exponential `TotalWeight` worklist decrease) and float32 subnormal vs ULP gap analysis.
