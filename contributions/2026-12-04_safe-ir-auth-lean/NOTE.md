# SAFE-IR: Evidence-Constrained Authorization for Agentic Incident Recovery: Constructive Lean 4 Universal Evidence-Gated Execution Safety proving enforcing `kExec <= kAuth <= kProp` bounds executed recovery actions within proposed actions `kExec <= kProp` with exact blocked-unverified count `(kProp - kAuth) + (kAuth - kExec) = kProp - kExec`

- **Original Paper:** Deepak Kumar Jain, [arXiv:2612.05996](https://arxiv.org/abs/2612.05996)
- **Date (UTC):** 2026-12-04T22:26:58Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`faf10cfeb359f571`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_safe_ir_auth.py`](src/verify_safe_ir_auth.py), [`lean/SafeIrAuth.lean`](lean/SafeIrAuth.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Deepak Kumar Jain ([arXiv:2612.05996](https://arxiv.org/abs/2612.05996), *SAFE-IR: Evidence-Constrained Authorization for Agentic Incident Recovery*) study SAFE-IR: Evidence-Constrained Authorization for Agentic Incident Recovery.

## Our Verified Contribution

1. **Universal Evidence-Gated Execution Safety proving enforcing `kExec <= kAuth <= kProp` bounds executed recovery actions within proposed actions `kExec <= kProp` with exact blocked-unverified count `(kProp - kAuth) + (kAuth - kExec) = kProp - kExec` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (SAFE-IR Evidence-Constrained Incident-Recovery Authorization Bound) (Python `0/0/0`, `faf10cfeb359f571`):** exact-Q/integer verification.
