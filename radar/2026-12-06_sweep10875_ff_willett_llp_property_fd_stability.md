# Sweep #10875 — Kirchberg LLP, Property FD & Very Flexible Stability for 3-Manifold, Limit, One-Relator & RAAGs (`arXiv:2603.18456`, Cycle #878)

- **Date:** 2026-12-06
- **Paper:** *The Local Lifting Property, Property FD, and stability of approximate representations*, `arXiv:2603.18456` (`Group C*-Algebras, Local Lifting Property, Property FD & Representation Stability`)
- **Contribution:** [#10326 — `contributions/2026-12-06_ff_willett_llp_property_fd_stability/NOTE.md`](../contributions/2026-12-06_ff_willett_llp_property_fd_stability/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-06-10905` | **Lemma ID:** `LEM-2026-12-06-333316237`
- **Verification:** **CLEAN PASS** — OVH Python (`verify_ff_willett_llp_property_fd_stability.py`, `-W error`, 138 exact corner-compression/Baumslag-Solitar rational rep/RAAG RFD checks, sha256 `064a5ed9cd1a8a30d44c1dac52f6c3a39edec5bb1d0f24afe9087a75d5ca7efc`) + Lean 4.36.0 (`FfWillettLlpPropertyFdStability.lean`, 20 theorems, `-DwarningAsError=true`, 0 `omega`, 0 bad axioms) (SHA-256 `064a5ed9cd1a8a30d44c1dac52f6c3a39edec5bb1d0f24afe9087a75d5ca7efc`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
- Stability via LLP + RFD (Theorem vfs intro): approximates asymptotic unitary representations by corners v_n^* pi_n v_n of finite-dimensional representations.
- LP & Property FD permanence (Theorem intro fd llp): closes LLP under amenable extensions and FD under amalgamated free products for 5 central geometric group classes.
- Measurable stability & BS(n,m) (Theorem intro thm md): establishes Property (E)MD for all listed groups and LP (without FD) for Baumslag-Solitar & Baumslag-Gersten groups.
