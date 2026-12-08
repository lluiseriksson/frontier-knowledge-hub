# Sweep #20582 — One Round or Two? Stateful Threshold Hash-Based Signatures from Symmetric Primitives (`arXiv:2612.11465`, Cycle #2130)

- **Date:** 2026-12-08
- **Paper:** *One Round or Two? Stateful Threshold Hash-Based Signatures from Symmetric Primitives*, `arXiv:2612.11465` (`Threshold Hash Signatures & WOTS+ Coding (cs.CR)`)
- **Contribution:** [#18796 — `contributions/2026-12-08_winternitz_checksum_incomparability/NOTE.md`](../contributions/2026-12-08_winternitz_checksum_incomparability/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-08-20612` | **Verifier SHA-256:** `204e8aed3c3cc9227452f4a6d3e87ebfa1a684576266fc73fa38f0510bc8fd61`
- **Verification:** **CLEAN PASS** — `python -W error verify_winternitz_checksum_incomparability.py` -> `CHECKS=4`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true WinternitzChecksumIncomparability.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified exhaustive incomparability across all 64 WOTS+ codewords (4^3) and birthday collision binding caps in [0, 1]
- Formalized 20 Init-only Lean 4.36.0 theorems including wots_checksum_strict_drop2, wotsSum3_nonneg, and bindCap_le_dH (ALL_ZERO_BAD)
