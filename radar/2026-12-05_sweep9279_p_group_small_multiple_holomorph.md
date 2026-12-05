# Sweep #9279 — Class-2 p-Groups With Minimal Multiple Holomorph |T(G)| = p - 1 (`arXiv:2611.35883`, Cycle #626)

- **Date:** 2026-12-05
- **Paper:** *Finite p-groups of class two with a small multiple holomorph II (arXiv:2611.35883)*, `arXiv:2611.35883` (`Group Theory / Multiple Holomorphs`)
- **Contribution:** [#8945 — `contributions/2026-12-05_p_group_small_multiple_holomorph/NOTE.md`](../contributions/2026-12-05_p_group_small_multiple_holomorph/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-05-9309` | **Lemma ID:** `LEM-2026-12-05-333315985`
- **Verification:** **CLEAN PASS** — OVH Python (python -W error verify_p_group_small_multiple_holomorph.py) passed 545 exact Baer-group, trilinear-form parity elimination, and Coxeter-bound checks (`CERT_SHA256=8bbd680858965b6fc3aa44ddd4d88ecb9ae8ee1323df932d9168417fcd24a24a`); Lean 4.36.0 (`PGroupSmallMultipleHolomorph.lean`) typechecked 20 theorems cleanly with -DwarningAsError=true and 0 forbidden axioms. (SHA-256 `8bbd680858965b6fc3aa44ddd4d88ecb9ae8ee1323df932d9168417fcd24a24a`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
Baer class-2 group law checks over so_3(F_p) (p=5,7) confirmed central commutators and cyclic eta_d quotients |T(G)| = p - 1 across 545 exact checks.
In type A_n (n >= 2), tau(X) = -X^t preserves Tr([X,Y]Z) and negates Tr((XY+YX)Z), collapsing invariant bilinear maps to 1D scalar multiples of the bracket.
Lean 4 PGroupSmallMultipleHolomorph.lean verified 20 theorems (zero bad axioms, CERT_SHA256 8bbd680858965b6fc3aa44ddd4d88ecb9ae8ee1323df932d9168417fcd24a24a).
