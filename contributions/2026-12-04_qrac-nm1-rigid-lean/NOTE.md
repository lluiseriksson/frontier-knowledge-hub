# Exact Rigidity of Optimal $(n,n-1)$ Quantum Random Access Codes: Constructive Lean 4 Universal `(n, n-1)` QRAC Message-to-Qubit Ratio proving compressing `2 <= n` classical bits into `n - 1` qubits shrinks state-space dimension strictly by half (`2 ^ (n - 1) < 2 ^ n ∧ 2 * 2 ^ (n - 1) = 2 ^ n`).

- **Original Paper:** Takayuki Suzuki, [arXiv:2612.05055](https://arxiv.org/abs/2612.05055)
- **Date (UTC):** 2026-12-05T06:45:36Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`dc5a1a828aebce17`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_qrac_nm1_rigid.py`](src/verify_qrac_nm1_rigid.py), [`lean/QracNm1Rigid.lean`](lean/QracNm1Rigid.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Takayuki Suzuki ([arXiv:2612.05055](https://arxiv.org/abs/2612.05055), *Exact Rigidity of Optimal $(n,n-1)$ Quantum Random Access Codes*) study Exact Rigidity of Optimal $(n,n-1)$ Quantum Random Access Codes.

## Our Verified Contribution

1. **Universal `(n, n-1)` QRAC Message-to-Qubit Ratio proving compressing `2 <= n` classical bits into `n - 1` qubits shrinks state-space dimension strictly by half (`2 ^ (n - 1) < 2 ^ n ∧ 2 * 2 ^ (n - 1) = 2 ^ n`). (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Optimal (n, n-1) Quantum Random Access Code Compression Dimension Identity) (Python `0/0/0`, `dc5a1a828aebce17`):** exact-Q/integer verification.
