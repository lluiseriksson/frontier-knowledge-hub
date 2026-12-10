# Perspectives concerning the conjectures of Bost, Baum--Connes, Farrell--Jones, and Novikov, and the Stable Gromov--Lawson--Rosenberg Conjecture (`arXiv:2612.09636`)

- **Cycle:** `#2874` | **Contrib:** `#23639` | **Sweep:** `#26220`
- **Opportunity ID:** `OPP-2026-12-10-26125`
- **Domain:** `Operator Algebras & Algebraic Topology, Bost / Baum-Connes / Farrell-Jones (math.KT)`
- **Python Verifier (`-W error`):** [`verify_bost_bc_fj_inheritance.py`](./verify_bost_bc_fj_inheritance.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=0ac89536660a6daa5d6e5241c15b00b4b22c1ddf7a4c0f21641d80f9606887aa`
- **Lean 4.36.0 Module:** [`BostBaumConnesFJ.lean`](./BostBaumConnesFJ.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies Q[S_3] group C*-involution axioms (a*)*=a and (ab)*=b*a*, von Neumann tracial state tau(a*a) = sum |a_g|^2, orthogonal trivial/alternating projections, and assembly comparison laws.

- Verified 3 exact Q[S_3] suites covering nonabelian involution anti-homomorphism, trace cyclicity, and orthogonal finite-subgroup idempotents
- Formalized 20 Init-only Lean 4.36.0 theorems including s3_inv_involutive, tracial_state_pos_on_nonzero, and bost_to_bc_comparison (ALL_ZERO_BAD)
