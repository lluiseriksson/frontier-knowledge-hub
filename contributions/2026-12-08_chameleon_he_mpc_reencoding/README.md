# Chameleon: Compute in HE, Re-encode via MPC for Private Transformer Inference (`arXiv:2612.11328`)

- **Cycle:** `#1867` | **Contrib:** `#18378` | **Domain:** `cs.CR` (Privacy-Preserving Machine Learning & Lattice Cryptography)
- **Paper:** *Chameleon: Compute in HE, Re-encode via MPC for Private Transformer Inference*, `arXiv:2612.11328`
- **Python Verifier:** [`verify_chameleon_he_mpc_reencoding.py`](./verify_chameleon_he_mpc_reencoding.py) (`python -W error`, exact integer/modular arithmetic)
- **Lean 4.36.0 Module:** [`lean/ChameleonHeMpcReencoding.lean`](./lean/ChameleonHeMpcReencoding.lean) (`20/20` constructive `Init`-only theorems, `-DwarningAsError=true`)

## Key Mathematical Structure Verified
1. **Boundary-State Sanitization (`Lem. boundary-sanitization`, `Thm. reenc-security`):** Evaluating source ciphertext $c \in R_q^2$ plus independent full-domain uniform mask $r \in R_q^2$ and fresh zero-encryption over Ring-LWE produces a blinded ciphertext $(c + r) \bmod q$ statistically uniform on $R_q^2$, hiding underlying HE inputs prior to MPC re-encoding.
2. **Additive Secret-Sharing & Cancellation (`Cor. hcmr-sanitization`):** Across any polynomial HCMR boundary schedule, two-party shares $(s_0, s_1)$ satisfying $(s_0 + s_1) \equiv m \pmod q$ reconstruct $m$ exactly in $\mathbb{Z}_q[X]/(X^N + 1)$ while leaking zero bits individually.
3. **Negacyclic Polynomial Ring Masking:** Exact verification of modular polynomial wrapping $X^N \equiv -1 \pmod{q, X^N + 1}$, bijection $(x \mapsto (x + r) \bmod q)$ invertibility, and noise-budget invariance under fresh re-encryption.
