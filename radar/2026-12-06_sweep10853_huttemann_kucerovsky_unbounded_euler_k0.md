# Sweep #10853 — Infinite Euler Characteristic chi_H via Iterated Holder Summability & Uncountable K_0(C_H(R)) (`arXiv:2604.13874`, Cycle #856)

- **Date:** 2026-12-06
- **Paper:** *An Euler characteristic for unbounded chain complexes*, `arXiv:2604.13874` (`Waldhausen Algebraic K-Theory, Unbounded Chain Complexes & Holder Summability`)
- **Contribution:** [#10304 — `contributions/2026-12-06_huttemann_kucerovsky_unbounded_euler_k0/NOTE.md`](../contributions/2026-12-06_huttemann_kucerovsky_unbounded_euler_k0/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-06-10883` | **Lemma ID:** `LEM-2026-12-06-333316215`
- **Verification:** **CLEAN PASS** — OVH Python (`verify_huttemann_kucerovsky_unbounded_euler_k0.py`, `-W error`, 645 exact Fraction Cesaro/Holder/Sturmian-density checks, sha256 `888a4be1bb3763289032d59c706191def7f2d27083453426a0842e442b02e366`) + Lean 4.36.0 (`HuttemannKucerovskyUnboundedEulerK0.lean`, 20 theorems, `-DwarningAsError=true`, 0 `omega`, 0 bad axioms) (SHA-256 `888a4be1bb3763289032d59c706191def7f2d27083453426a0842e442b02e366`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
- Holder/Cesaro Euler invariant: extends chi(C) to unbounded chain complexes by iterated length-weighted homology rank averaging.
- Waldhausen K-theory structure: C_H(R) admits cofibrations and weak equivalences defining all higher K_n(C_H(R)).
- Uncountable K_0 theorem: constructs a direct surjection K_0(C_H(R)) -> R, proving uncountability of K_0.
