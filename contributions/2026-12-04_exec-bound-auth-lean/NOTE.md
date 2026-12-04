# Execution-Bound Authorization for Delegated AI Agents: Constructive Lean 4 Universal Least-Privilege Scope Contraction proving nonzero revoked permissions `pRev >= 1` under `pBound + pRev = pBroad` enforces `pBound < pBroad`

- **Original Paper:** Ali Akarma, Gohar Ali, Toqeer Ali Syed, Salman Jan, Mansur Arief, [arXiv:2612.00103](https://arxiv.org/abs/2612.00103)
- **Date (UTC):** 2026-12-04T12:06:29Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`59a864c83d1a700d`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_exec_bound_auth.py`](src/verify_exec_bound_auth.py), [`lean/ExecBoundAuth.lean`](lean/ExecBoundAuth.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Ali Akarma, Gohar Ali, Toqeer Ali Syed, Salman Jan, Mansur Arief ([arXiv:2612.00103](https://arxiv.org/abs/2612.00103), *Execution-Bound Authorization for Delegated AI Agents*) study Execution-Bound Authorization for Delegated AI Agents.

## Our Verified Contribution

1. **Universal Least-Privilege Scope Contraction proving nonzero revoked permissions `pRev >= 1` under `pBound + pRev = pBroad` enforces `pBound < pBroad` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Execution-Bound Delegated Agent Authorization Scope Contraction) (Python `0/0/0`, `59a864c83d1a700d`):** exact-Q/integer verification.
