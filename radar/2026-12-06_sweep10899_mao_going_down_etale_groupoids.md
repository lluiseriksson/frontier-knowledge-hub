# Sweep #10899 — Going-Down Principle for LCH Étale Groupoids, Rips Complexes & FrGr -> KK Pseudofunctor (`arXiv:2602.19787`, Cycle #902)

- **Date:** 2026-12-06
- **Paper:** *A going-down principle for etale groupoids and the Baum-Connes conjecture*, `arXiv:2602.19787` (`Étale Groupoids, Baum-Connes Conjecture & Equivariant KK-Theory`)
- **Contribution:** [#10350 — `contributions/2026-12-06_mao_going_down_etale_groupoids/NOTE.md`](../contributions/2026-12-06_mao_going_down_etale_groupoids/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-06-10929` | **Lemma ID:** `LEM-2026-12-06-333316261`
- **Verification:** **CLEAN PASS** — OVH Python (`verify_mao_going_down_etale_groupoids.py`, `-W error`, 87 exact barycentric subdivision face/Euler and finite étale cutoff checks, sha256 `0e6b740020c73215c5bb73451df5e21109bb9af23a18b96d539da5a3f6360828`) + Lean 4.36.0 (`MaoGoingDownEtaleGroupoids.lean`, 20 theorems, `-DwarningAsError=true`, 0 `omega`, 0 bad axioms) (SHA-256 `0e6b740020c73215c5bb73451df5e21109bb9af23a18b96d539da5a3f6360828`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
- General étale going-down principle (Theorems main thm A, main thm B): lifts Chabert-Echterhoff-Oyono-Oyono and Bönicke from ample to arbitrary LCH étale groupoids via typed barycentric Rips decompositions satisfying (H_1), (H_2).
- Bicategorical pseudofunctor & Baum-Connes split injectivity (Theorem pseudofunctor): constructs FrGr -> KK realizing Miller's correspondence induction functor and proves split injectivity of mu_{G,A} under strong amenability at infinity.
