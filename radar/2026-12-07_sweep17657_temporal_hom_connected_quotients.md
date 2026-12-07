# Sweep #17657 — Temporal Homomorphisms via Connected Quotients (`arXiv:2612.06348`, Cycle #1430)

- **Date:** 2026-12-07
- **Paper:** *Counting temporal homomorphisms from partially ordered patterns: Connected quotients and bounded total cycle rank*, `arXiv:2612.06348` (`cs.CC / math.CO`)
- **Contribution:** [#16510 — `contributions/2026-12-07_temporal_hom_connected_quotients/NOTE.md`](../contributions/2026-12-07_temporal_hom_connected_quotients/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-07-17687` | **Lemma ID:** `LEM-2026-12-07-333316789`
- **Verification:** **CLEAN PASS** — 20/20 Lean 4.36.0 zero-axiom theorems + exact Fraction strict-reciprocity & chain-detector verifier (SHA-256 `1327251f8bef4eee5986ba40603fb84adbe0bc31c67f38722cd0e166ecb1300c`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
Established cqw(P) <= tw(T(P)) for temporal patterns P=(H,R,theta) and #W[1]-hardness when connected quotient width is unbounded.
Constructed signed alternating chain detector over negative-weight upper sets (evaluating to 1 when connected and 0 on split orders) and proved strict order polynomial evaluation at s=-1 equals (-1)^|R|.
Proved bounded cycle-rank dichotomy: for cycle rank <= d, degeneracy <= max(2,d+1), forest toadwidth k satisfies tw(T(P)) <= 27k-1, and cycle splitting costs at most 2(2^d-1) binary refinements.
