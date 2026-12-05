# Cycle #434 — $O(p^{-1})$ Scaling Law for Counterdiabatic-Inspired QAOA (`arXiv:2612.04812`)

**Authors:** Ayan Biswas, Navin Kashyap, Aditya Gopalan (IISc Bangalore)  
**Domain:** `quant-ph` (Quantum Approximate Optimization Algorithm, Counterdiabatic Driving, Syndrome Decoding)  
**Deliverables:**
- `verify_cd_qaoa_scaling_law.py` — Pure-stdlib zero-float rational matrix, BCH series, and exhaustive code-spectrum verifier (`python -W error`, `OVERALL: ALL PASS`)
- `CdQaoaScalingLaw.lean` — 20 constructive zero-dependency Lean 4.36.0 theorems (`0 sorry`, `0 Classical.choice`, `0 Quot.sound`)
- `cert_cd_qaoa_scaling_law.json` — Deterministic SHA-256 certificate (`afb09261f5eb92edb58d681237e13549324a604f5f10e552c255341536746e3d`)

## Audited Results
1. **Second-Order BCH Matching & Weyl Gap Preservation (`Theorem thm:main_scaling(b)`, `Lemma lem:cd-adiabatic`):**
   - Verified on the exact 4D Hilbert space of the asymmetric 2-qubit Ising Hamiltonian ($H_C = \mathrm{diag}(21, -15, -5, -1)/10$, unique minimum $-1.5$ at $|01\rangle$, gap $1$, $H_M = -(X_0 + X_1)$) that $\exp(-i\beta_j H_M)\exp(-i\gamma_j H_C)$ matches $\exp(-i\tau F_\tau(t_j))$ identically through $O(\tau^2)$ over exact $\mathbb{Q}[i]$ rational matrices ($\tau \in \{1/5, 1/8\}$).
   - Proved AM-GM Trotter bound $4ab \le (a+b)^2$, Weyl gap bound $\Delta_\tau \ge \Delta/2$, and exponent separation $O(p^{-1}) \le O(p^{-2/3})$.
2. **Exhaustive Classical Syndrome-Decoding Optimality (`Section sec:decoding`, $\eta = 4, \alpha = 1$):**
   - `[7,4,3]` Hamming (`128` errors, `8` syndromes), `[7,3,4]` dual (`128` errors, `16` syndromes), and `[8,4,4]` extended Hamming (`256` errors, `16` syndromes): exhaustively checked across every syndrome that **every single maximizer** of $\hat C$ is an exact minimum-weight error for that syndrome.
   - Verified the quantum stabilizer Pauli-weight indicator $W_i = \frac{1}{2}(Z_i Z_{n+i} + Z_i + Z_{n+i} - 1)$ yields $+1$ iff $I$ and $-1$ on $\{X, Y, Z\}$.
