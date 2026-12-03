# STAPIN and PinSight: Extending Intel Pin with Source-Level Semantics: Constructive Lean 4 Zero-Axiom [] Universal Query-Completion vs Semantic-Soundness Separation & Multiplicative Overhead Composition

- **Original Paper:** Harish Patil, Idan Shalom, Pablo Sebastian Cabot, Mircea Gherzan, Muhammad Mustafa, [arXiv:2612.00363](https://arxiv.org/abs/2612.00363)
- **Date (UTC):** 2026-12-03T17:02:13Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`c7427b4e544a1a13`), Lean 4.36.0 `3/3` (`0 Classical.choice`)
- **Files:** [`src/verify_stapin_pinsight_dbi.py`](src/verify_stapin_pinsight_dbi.py), [`lean/StapinPinsightDbi.lean`](lean/StapinPinsightDbi.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Harish Patil, Idan Shalom, Pablo Sebastian Cabot, Mircea Gherzan, Muhammad Mustafa ([arXiv:2612.00363](https://arxiv.org/abs/2612.00363), *STAPIN and PinSight: Extending Intel Pin with Source-Level Semantics*) extend Intel Pin with debugger-derived source semantics at 1.21x geometric-mean overhead across 22 SPEC CPU2017 cases and expose an MCP server.

## Our Verified Contribution

1. **Zero-Axiom [] Universal Query-Completion vs Semantic-Soundness Separation & Multiplicative Overhead Composition (Lean 4 `3/3`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q 1.21x = (11/10)^2 Overhead & Check-Count Audit (Python `0/0/0`, `c7427b4e544a1a13`):** exact-Q/integer verification.
