# Linear Codes Exceeding the Gilbert-Varshamov Bound (arXiv:2612.08065)

- **Source:** arXiv:2612.08065 (*Linear codes exceeding the Gilbert-Varshamov bound*)
- **Python verifier:** [verify_gv_exceeding_odd_circuit_linear_codes.py](verify_gv_exceeding_odd_circuit_linear_codes.py) (pure stdlib, zero floats)
- **Lean 4.36.0 module:** [GvExceedingOddCircuitLinearCodes.lean](lean/GvExceedingOddCircuitLinearCodes.lean) (20 Init-only theorems, `ALL_ZERO_BAD` axioms)

## Mathematical Summary

1. Punctured Hamming ball volumes $V(n,d) = \sum_{i=1}^{d-1}\binom{n}{i}$ and exact rational GV comparison $c n \cdot 2^n / V(n,d) > 2^n / (1 + V(n,d))$.
2. Walsh-Hadamard orthogonality $\langle \chi_y, \chi_z\rangle = 2^n \delta_{y,z}$ on $\mathbb{F}_2^n$ and punctured-ball Parseval / expectation identities ($\mathbb{E}_y[\hat\mu(y)] = 0$, $\sum_y \hat\mu(y)^2 = 2^n/V$).
3. Odd-circuit elimination: when $K_0 = \ker(M) \cap B(0,d-1)\setminus\{0\}$ admits no odd minimal linearly dependent subset, a single linear functional $v$ satisfying $v \cdot k \equiv 1 \pmod 2$ on $K_0$ clears $K_0$ while costing at most one codimension bit.
