# Cycle #446 — *Algebraic Kolmogorov–Arnold representation theorem for quantum measurement* (`arXiv:2606.09584`)

- **Author:** Sviatoslav V. Dzhenzher
- **Domain:** `quant-ph` / `math-ph`
- **OV Check:** `OV=0` (staged `..\papers\2606_09584\mains\qka-alg-meas.tex`)

## Core Technical Results Audited & Verified (`Z`, `Q`, `Q[i]`, zero floats)
1. **Lemma `l:ka-poly` (Schinzel Prime-Power Algebraic KA Theorem):**
   - Verified full-rank solvability and exact rational polynomial reconstruction using linear prime-power inner layers $\ell_j(x) = \sum_k \pi_k^j x_k$ for $(n=2, d=2, m=3)$, $(n=2, d=3, m=4)$, and $(n=3, d=2, m=6)$.
2. **Theorem `t:qka-fact` (2-Qubit Entangling Target Observable, $m = \binom{4n-1}{n} = 21$):**
   - Built all $21 \times 2$ universal inner qubit Pauli observables $\Abf_{j,k} \in \mathcal{O}(\mathbb{C}^2)$ over $\mathbb{Z}$ from the first 6 primes $\{2,3,5,7,11,13\}$ and solved the exact degree-2 $\mathbb{Q}$-Vandermonde systems for an entangling 2-qubit target $T = Z\otimes Z + 2 X\otimes Y - 3 Y\otimes Z + I\otimes X + 5 I\otimes I$.
   - Verified $\operatorname{tr}(T(\rho_1 \otimes \rho_2)) = \sum_{j=1}^{21} g_j(\operatorname{tr}(\Abf_{j,1}\rho_1) + \operatorname{tr}(\Abf_{j,2}\rho_2))$ identically over $\mathbb{Q}[i]$.
3. **Theorems `t:qka-stab-meas` & `t:qka-stab-q-ch` (Measurement Attacks & Heisenberg Channel Attacks):**
   - Applied explicit rational operator disturbances $\Delta_{j,k}$ to every inner observable $\Abf_{j,k}$, re-solved outer polynomials $\tilde{g}_j$ over $\mathbb{Q}$, and confirmed exact output preservation without re-training inner measurements.
   - Verified exact Heisenberg duality $\operatorname{tr}(T\Phi(\rho_{\text{in}})) = \operatorname{tr}(\Phi^*(T)\rho_{\text{in}})$ on $\mathbb{C}^4$ over $\mathbb{Q}[i]$ alongside the combinatorial scaling $m = \binom{4n-1}{n}$ for $n=1..5$ and polarization comparison.

## Verification Summary
- Pure-stdlib zero-float verifier: `verify_quantum_ka_representation.py` (`python -W error`, `OVERALL: ALL PASS`)
- Lean 4.36.0 formalization: `QuantumKaRepresentation.lean` (20 constructive theorems, `0 sorry`, `0 warnings`, `0 Classical.choice`, `0 Quot.sound`)
