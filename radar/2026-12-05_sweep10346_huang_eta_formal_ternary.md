# Sweep #10346 — Eta-Periodic Walter Ring, Framed Involutions and Lazard/Quillen Theorems for MSp[eta^{-1}] (`arXiv:2607.06795`, Cycle #794)

- **Date:** 2026-12-05
- **Paper:** *On eta-periodic Formal Ternary Laws*, `arXiv:2607.06795` (`Motivic Cobordism, Formal Ternary Laws & Witt Rings`)
- **Contribution:** [#9884 — `contributions/2026-12-05_huang_eta_formal_ternary/NOTE.md`](../contributions/2026-12-05_huang_eta_formal_ternary/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-05-10376` | **Lemma ID:** `LEM-2026-12-05-333316153`
- **Verification:** **CLEAN PASS** — OVH Python (`verify_huang_eta_formal_ternary.py`, `-W error`, 352 exact FTL-S3/ternary-assoc/Mobius-involution checks, sha256 `6f4aa5d2c984212b2b03493a4d26d54d6fd159824e0047d564f3822634920656`) + Lean 4.36.0 (`HuangEtaFormalTernary.lean`, 20 theorems, `-DwarningAsError=true`, 0 `omega`, 0 bad axioms) (SHA-256 `6f4aa5d2c984212b2b03493a4d26d54d6fd159824e0047d564f3822634920656`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
- Purely 2-primary generation gap: Borel-class geometric formal ternary laws fail to generate MSp[eta^{-1}]_* integrally yet generate MSp[eta^{-1}]_*[1/2].
- Framed involution & Quillen idempotent: splits MSp[eta^{-1}]_* canonically into R_fr tensor MSL[eta^{-1}]_* with telescope MSL[eta^{-1}].
- Lazard & Quillen-type comparison: universal Walter ring W^eta becomes isomorphic to L[1/2] after inverting 2 and embeds injectively into MSp[eta^{-1}]_*.
