# One Round or Two? Stateful Threshold Hash-Based Signatures from Symmetric Primitives (`arXiv:2612.11465`)

- **Cycle:** `#2130` | **Contrib:** `#18796` | **Sweep:** `#20582`
- **Opportunity ID:** `OPP-2026-12-08-20612`
- **Domain:** `Threshold Hash Signatures & WOTS+ Coding (cs.CR)`
- **Python Verifier (`-W error`):** [`verify_winternitz_checksum_incomparability.py`](./verify_winternitz_checksum_incomparability.py) — `CHECKS=4`, `OVERALL: ALL PASS`, `CERT_SHA256=204e8aed3c3cc9227452f4a6d3e87ebfa1a684576266fc73fa38f0510bc8fd61`
- **Lean 4.36.0 Module:** [`lean/WinternitzChecksumIncomparability.lean`](./lean/WinternitzChecksumIncomparability.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies exhaustive pairwise incomparability of Winternitz checksum codewords S(d) = p_m B - sum m_j(d) and birthday binding caps.

- Verified exhaustive incomparability across all 64 WOTS+ codewords (4^3) and birthday collision binding caps in [0, 1]
- Formalized 20 Init-only Lean 4.36.0 theorems including wots_checksum_strict_drop2, wotsSum3_nonneg, and bindCap_le_dH (ALL_ZERO_BAD)
