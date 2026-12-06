# Sweep #10891 — Cobordism-Valued Witten String Equation on Mbar_{0,n} & Explicit Lazard Fundamental Classes (`arXiv:2603.03829`, Cycle #894)

- **Date:** 2026-12-06
- **Paper:** *Cobordism-valued intersection theory on Mbar_{0,n}*, `arXiv:2603.03829` (`Algebraic Cobordism, Moduli Spaces Mbar_{0,n} & Formal Group Laws`)
- **Contribution:** [#10342 — `contributions/2026-12-06_ellis_bloor_cobordism_m0n/NOTE.md`](../contributions/2026-12-06_ellis_bloor_cobordism_m0n/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-06-10921` | **Lemma ID:** `LEM-2026-12-06-333316253`
- **Verification:** **CLEAN PASS** — OVH Python (`verify_ellis_bloor_cobordism_m0n.py`, `-W error`, 1089 exact genus-0 multinomial string recursion and FGL inverse checks, sha256 `73cc30aec4b7340bc5d26de5de4c0fb099535c01b9a161059fc01f58528c1dd7`) + Lean 4.36.0 (`EllisBloorCobordismM0n.lean`, 20 theorems, `-DwarningAsError=true`, 0 `omega`, 0 bad axioms) (SHA-256 `73cc30aec4b7340bc5d26de5de4c0fb099535c01b9a161059fc01f58528c1dd7`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
- Cobordism string equation on Mbar_{0,n} (Theorem MainTheorem): recursively evaluates integral algebraic cobordism intersections of psi-classes via boundary divisors D^T = Mbar_{0,|T|+1} x Mbar_{0,|T^c|+1} and universal Lazard coefficients b_{ij}.
- Fundamental classes & K-theory specialization (up to n=8): determines [Mbar_{0,n+1}] in L^* = Z[u_1, u_2, ...] and specializes via Conner-Floyd to topological/algebraic K-theory.
