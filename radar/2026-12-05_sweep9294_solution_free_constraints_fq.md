# Sweep #9294 — Asymptotic Independence of Solution-Free Constraints over F_q (`arXiv:2611.40490`, Cycle #641)

- **Date:** 2026-12-05
- **Paper:** *Asymptotic independence of solution-free constraints over finite fields (arXiv:2611.40490)*, `arXiv:2611.40490` (`Combinatorics & Finite Fields / Container Independence`)
- **Contribution:** [#8960 — `contributions/2026-12-05_solution_free_constraints_fq/NOTE.md`](../contributions/2026-12-05_solution_free_constraints_fq/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-05-9324` | **Lemma ID:** `LEM-2026-12-05-333316000`
- **Verification:** **CLEAN PASS** — OVH Python (python -W error verify_solution_free_constraints_fq.py) passed 95 exact Green-Ruzsa d_Sigma(Z/NZ), Mersenne d_Pi(F_{2^d}^x) bounds in [1/3, 2/5], and sum-free/product-free F_p checks (`CERT_SHA256=1a821acff3f7f99a177b0d9236a590769b4a6b646a3c34512ef2c1421f6ae63f`); Lean 4.36.0 (`SolutionFreeConstraintsFq.lean`) typechecked 20 theorems cleanly with -DwarningAsError=true and 0 forbidden axioms. (SHA-256 `1a821acff3f7f99a177b0d9236a590769b4a6b646a3c34512ef2c1421f6ae63f`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
Exact rational checks confirmed Green-Ruzsa d_Pi(F_{2^d}^x) = d_Sigma(Z/(2^d-1)Z) lies in [1/3, 2/5] (attaining 2/5 whenever 4|d) across N<=64 (95 total checks).
Verified explicit middle-third sum-free intervals of size floor((p+1)/3) and quadratic nonresidue product-free sets of size (p-1)/2 across primes p in {7,11,13,17,19}.
Lean 4 SolutionFreeConstraintsFq.lean typechecked 20 theorems cleanly (0 bad axioms, CERT_SHA256 1a821acff3f7f99a177b0d9236a590769b4a6b646a3c34512ef2c1421f6ae63f).
