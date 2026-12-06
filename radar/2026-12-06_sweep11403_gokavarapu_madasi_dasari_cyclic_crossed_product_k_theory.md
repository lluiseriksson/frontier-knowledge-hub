# Sweep #11403 — Cyclic Crossed-Product Envelopes and Arity-Detecting Relative K-Theory for n-Ary Algebras (`arXiv:2512.11102`, Cycle #961)

- **Date:** 2026-12-06
- **Paper:** *Cyclic crossed-product envelopes and arity-detecting relative K-theory of automorphism-derived n-ary algebras*, `arXiv:2512.11102` (`Higher Algebraic K-Theory & Polyadic Algebras`)
- **Contribution:** [#10741 — `contributions/2026-12-06_gokavarapu_madasi_dasari_cyclic_crossed_product_k_theory/NOTE.md`](../contributions/2026-12-06_gokavarapu_madasi_dasari_cyclic_crossed_product_k_theory/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-06-11433` | **Lemma ID:** `LEM-2026-12-06-333316320`
- **Verification:** **CLEAN PASS** — OVH Python (`verify_gokavarapu_madasi_dasari_cyclic_crossed_product_k_theory.py`, `-W error`, 138 exact Hosszu-Gluskin n-ary associativity over GL_2(Z/pZ) & (X x X)/C_m orbit-stabilizer block checks, sha256 `cce8bb249fefe5cb3cec1209ecc72ef37e6923ee37ac42005f725d90431cc6a8`) + Lean 4.36.0 (`GokavarapuMadasiDasariCyclicCrossedProductKTheory.lean`, 20 theorems, `-DwarningAsError=true`, 0 `omega`, 0 bad axioms) (SHA-256 `cce8bb249fefe5cb3cec1209ecc72ef37e6923ee37ac42005f725d90431cc6a8`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
- Cyclic Crossed-Product Envelopes (Equations 1.2-1.3): reduces higher-arity endpoint-anchored modules to cyclically equivariant bimodules with explicit orbit-stabilizer block decompositions.
- Arity-Detecting Relative K-Theory (Equations 1.5-1.9): computes hofib K(F_m) ~ K(k)^{m-1} x Omega K(k; Z/m), extracting arity m=n-1 at pi_{-1} despite identical ordinary spectra.
