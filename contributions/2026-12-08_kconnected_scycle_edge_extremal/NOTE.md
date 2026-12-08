# Extremal results for k-connected graphs in which every edge or every vertex lies on an s-cycle (`arXiv:2612.11124`)

- **Cycle:** `#1901` | **Contrib:** `#18412` | **Sweep:** `#19908`
- **Opportunity ID:** `OPP-2026-12-08-19938`
- **Domain:** `Extremal Graph Theory & Connectivity (math.CO)`
- **Python Verifier (`-W error`):** [`verify_kconnected_scycle_edge_extremal.py`](./verify_kconnected_scycle_edge_extremal.py) — `CHECKS=202`, `OVERALL: ALL PASS`, `CERT_SHA256=f561602da19868f86539884239ad4ab2d8ebc1edb8cb2218122d94320ea9e7a1`
- **Lean 4.36.0 Module:** [`lean/KconnectedScycleEdgeExtremal.lean`](./lean/KconnectedScycleEdgeExtremal.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Completely determines minimum edge size f(k,n,s) of k-connected graphs whose every edge lies on an s-cycle, including 2n-2 at k=s=3 and (3n+3)/2 at k=3,s=4 (odd n>=9), plus exact uniqueness classification.

- Verified exact vertex connectivity & explicit s-cycle edge coverings on cactus, diamond, wheel W_4, and 4-connected circulant C_n^2 graphs matching f(k,n,s) across all 5 regimes
- Formalized 20 Init-only Lean 4.36.0 theorems for (3n+3)/2 = ceil(3n/2)+1 odd-order gap, 2*f(3,n,3) >= 3n+1 (n>=5), and circulant 2rn/2 = rn size (ALL_ZERO_BAD)
