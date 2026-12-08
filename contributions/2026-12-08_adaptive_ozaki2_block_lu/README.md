# Adaptive Accuracy-Driven Ozaki-II CRT and Block LU (`arXiv:2612.11504`)

Pure-stdlib exact CRT matrix-multiplication verification and zero-axiom Lean 4.36.0 (`Init`-only) formalization of scalar vs componentwise precision gaps in Ozaki-II (arXiv:2612.11504):

- Exact integer CRT GEMM reconstruction across coprime odd moduli pools $\{3,5,7,11\}$ and $\{5,7,11,13,17\}$.
- Exhaustive verification of Lemma `lem:oz2-gemm-scalar-componentwise-gap`: $0 \le M^*_{\mathrm{scalar}} - M^*_{\mathrm{entry}} \le 3$ and $0 \le N^*_{\mathrm{scalar}} - N^*_{\mathrm{entry}} \le 1$ when $p_{N+1} \ge 8 = 2^3$.

## Files
- `verify_adaptive_ozaki2_block_lu.py` — pure-stdlib exact CRT GEMM & gap verifier.
- `lean/AdaptiveOzaki2BlockLu.lean` — 20 constructive `Init`-only theorems (`ALL_ZERO_BAD`).
