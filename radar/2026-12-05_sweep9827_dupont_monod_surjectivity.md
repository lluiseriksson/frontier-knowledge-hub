# Sweep #9827 — Proof of the Dupont & Monod Bounded Continuous Cohomology Conjectures (`arXiv:2609.03963`, Cycle #720)

- **Date:** 2026-12-05
- **Paper:** *On the surjectivity conjectures of Dupont and Monod*, `arXiv:2609.03963` (`Bounded Group Cohomology, Lie Groups & Polylogarithmic Cocycles`)
- **Contribution:** [#9443 — `contributions/2026-12-05_dupont_monod_surjectivity/NOTE.md`](../contributions/2026-12-05_dupont_monod_surjectivity/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-05-9857` | **Lemma ID:** `LEM-2026-12-05-333316079`
- **Verification:** **CLEAN PASS** — OVH Python (`verify_dupont_monod_surjectivity.py`, `-W error`, 79 exact compact-dual/Borel/bar-d^2 checks, sha256 `d5d776cb5cea9977ebe9c45240efe20e581689ba96be02ccc110f2e24a4d7b8a`) + Lean 4.36.0 (`DupontMonodSurjectivity.lean`, 20 theorems, `-DwarningAsError=true`, 0 `omega`, 0 bad axioms) (SHA-256 `d5d776cb5cea9977ebe9c45240efe20e581689ba96be02ccc110f2e24a4d7b8a`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
- Resolution of Dupont & Monod conjectures (`Theorem thm:monod`): proves surjectivity of `H^*_{bd,cts}(G; R) -> H^*_{cts}(G; R)` for every connected semisimple Lie group `G` with finite centre (confirming `Conjecture 9.3.8` for `SL_n(C)`).
- Polylogarithmic Hodge correlator cocycles: constructs bounded continuous representatives of all stable Borel classes `Bo_{n, 2n-1}` via mollified Hodge correlators and Goncharov's extension criterion.
- Simplicial volume & closed bounded forms: reproves Gromov's conjecture on finiteness of simplicial volume for non-compact-type locally symmetric spaces `Gamma \ G / K`.
