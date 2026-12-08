# Auditing and Extending Constant-Memory Hybrid Reasoning Models

- **arXiv ID:** `2612.10981` (`cs.LG`)
- **Author:** Yang Xiao
- **Paper:** *Auditing and Extending Constant-Memory Hybrid Reasoning Models: Theory, Intervention-Based Diagnostics, and Transactional Serving on EdgeRock-4B*
- **Corpus Coordinates:** Batch 253 (`#1970`), `SW=19977`, `CN=18481`

## Summary of Verified Results

1. **Exact RoPE Relative-Position Group Law & Top-$K$ Immutable Merge Invariants (`eq:layer-pattern`–`eq:memory-qkv`):**
   Pure-`Fraction` rational orthogonal matrix algebra over Pythagorean phase angles verifies exact $SO(2)$ rotation closure $R(\theta_t)^\top R(\theta_s) = R(\theta_t - \theta_s)$, norm preservation $\|R(\theta)q\|_2^2 = \|q\|_2^2$, bounded top-$K$ merge associativity and threshold monotonicity over partitioned sequence banks, and constant-memory state footprint conservation across recurrent blocks.
2. **Constructive Lean 4.36.0 (`Init`-only):**
   `lean/EdgeRockHybridMemoryInvariants.lean` formalizes 20 axiom-clean constructive theorems (`ALL_ZERO_BAD`, `-DwarningAsError=true`) for `SO(2)` determinant/norm invariance, relative positional shift invariance, constant state-slot conservation, and top-$K$ threshold monotonicity.

## Verification

- Python (`python -W error verify_edgerock_hybrid_memory_invariants.py`): zero-float exact rational group & top-$K$ verification.
- Lean 4.36.0 (`lean/EdgeRockHybridMemoryInvariants.lean`): 20/20 verified theorems, zero `sorry`/`omega`/`simp`/`Classical.choice`.
