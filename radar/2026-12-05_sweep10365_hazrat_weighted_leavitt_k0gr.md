# Sweep #10365 — Fullness of K_0^gr for Weighted Leavitt Path Algebras & Weight Separation (`arXiv:2606.15075`, Cycle #813)

- **Date:** 2026-12-05
- **Paper:** *The graded Grothendieck group K_0^gr is full for weighted Leavitt path algebras*, `arXiv:2606.15075` (`Graded K-Theory, Weighted Leavitt Path Algebras & Talented Monoids (15,200 MILESTONE)`)
- **Contribution:** [#9903 — `contributions/2026-12-05_hazrat_weighted_leavitt_k0gr/NOTE.md`](../contributions/2026-12-05_hazrat_weighted_leavitt_k0gr/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-05-10395` | **Lemma ID:** `LEM-2026-12-05-333316172`
- **Verification:** **CLEAN PASS** — OVH Python (`verify_hazrat_weighted_leavitt_k0gr.py`, `-W error`, 240 exact weighted-confluence/K0gr/talented-monoid checks, sha256 `93733cdadc36d086bb0fd851ff9b4a81843f360af1ee9aa8a7b77c64d3c00044`) + Lean 4.36.0 (`HazratWeightedLeavittK0gr.lean`, 20 theorems, `-DwarningAsError=true`, 0 `omega`, 0 bad axioms) (SHA-256 `93733cdadc36d086bb0fd851ff9b4a81843f360af1ee9aa8a7b77c64d3c00044`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
- Fullness of K_0^gr (Theorems weightedlift, mainresult-sec3, thm:classify-gLAs): lifts graded K_0^gr homomorphisms to graded *-algebra homomorphisms for arbitrary weighted graphs (E,w), generalizing Arnone-Vas.
- Weight detection & Leavitt classification: separates weighted from unweighted Leavitt path algebras via K_0^gr when ordinary K_0(L_k(n,n+k)) = Z/kZ loses n.
- Cancellative talented monoid (Theorem prop:cancel-gmonoid): proves cancellativity of M_{(E,w)} and T_{(E,w)} for acyclic weighted graphs via confluent weighted graph rewriting.
