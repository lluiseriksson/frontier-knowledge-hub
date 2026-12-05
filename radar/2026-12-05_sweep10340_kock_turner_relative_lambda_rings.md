# Sweep #10340 — Exterior Power Operations and Lambda-Ring Structure on Relative K-Theory (`arXiv:2607.09538`, Cycle #788)

- **Date:** 2026-12-05
- **Paper:** *Exterior Power Operations on Relative K-Theory*, `arXiv:2607.09538` (`Relative K-Theory, Lambda-Rings & Exact Categories`)
- **Contribution:** [#9878 — `contributions/2026-12-05_kock_turner_relative_lambda_rings/NOTE.md`](../contributions/2026-12-05_kock_turner_relative_lambda_rings/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-05-10370` | **Lemma ID:** `LEM-2026-12-05-333316147`
- **Verification:** **CLEAN PASS** — OVH Python (`verify_kock_turner_relative_lambda_rings.py`, `-W error`, 814 exact universal lambda-polynomial/Adams/Grayson-triple checks, sha256 `e4ee362cf4581f8a1a5ae64dd42833e597eb80185ec7771229bd197e79cd767e`) + Lean 4.36.0 (`KockTurnerRelativeLambdaRings.lean`, 20 theorems, `-DwarningAsError=true`, 0 `omega`, 0 bad axioms) (SHA-256 `e4ee362cf4581f8a1a5ae64dd42833e597eb80185ec7771229bd197e79cd767e`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
- Non-unital lambda-ring structure on K_n[F]: constructs lambda^k : K_n[F] -> K_n[F] for all n >= 0 with additive lambda^k and zero products in higher degrees n >= 1.
- Redundancy of the product axiom: proves via Pol^0_{<infty}(Z) -> End(B[F]) that sum + composition axioms force the product axiom in rings without unity.
- Bass-Grayson bridge & localization compatibility: shows K_0^B[F] ~= K_0[F] and every map in the relative K-theory localization long exact sequence preserves lambda^k.
