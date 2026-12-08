# Tropical $(\max,+)$ Serial Production Line Throughput Estimation

- **arXiv ID:** `2612.11536` (`math.OC`)
- **Author:** Silvestro Vespoli
- **Paper:** *A Transformer that estimates the throughput of serial production lines from the processing-time distribution of each station*
- **Corpus Coordinates:** Batch 255 (`#1982`), `SW=19989`, `CN=18493`

## Summary of Verified Results

1. **Exact BAS / BBS / CONWIP Tropical $(\max, +)$ Recurrences & Bottleneck Throughput Bound (`eq:y`–`eq:conwip`):**
   Pure-`Fraction` simulation across multi-station serial lines ($K \in \{3,4,5\}$) verifies monotonicity of blocking-after-service departure recurrences $D_i(n) = \max(S_i(n) + \tau_i(n), D_{i+1}(n - b_i - 1))$, time-shift equivariance $D_i(n; \tau + c) = D_i(n; \tau) + n c$ in deterministic balanced lines, exact bottleneck ceiling $\mathrm{TH} \le r_b = (\max_i \mu_i)^{-1}$ yielding normalized throughput $y = \mathrm{TH} / r_b \in (0, 1]$, and CONWIP WIP loop closure.
2. **Constructive Lean 4.36.0 (`Init`-only):**
   `lean/TropicalSerialProductionThroughput.lean` formalizes 20 axiom-clean constructive theorems (`ALL_ZERO_BAD`, `-DwarningAsError=true`) for max-plus addition shift invariance, departure monotonicity under buffer capacities $b_i$, completion causality ($S_i \le C_i \le D_i$), bottleneck rate bounds, and CONWIP job conservation.

## Verification

- Python (`python -W error verify_tropical_serial_production_throughput.py`): zero-float exact rational max-plus queuing verification.
- Lean 4.36.0 (`lean/TropicalSerialProductionThroughput.lean`): 20/20 verified theorems, zero `sorry`/`omega`/`simp`/`Classical.choice`.
