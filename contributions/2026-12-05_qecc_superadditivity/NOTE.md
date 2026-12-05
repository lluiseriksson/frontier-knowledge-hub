# Constructive Superadditivity of Classical Communication via QECCs (`arXiv:2612.06131`)

- **Author:** Peixue Wu (Syracuse University)
- **Cycle:** #438 (`2026-12-05`)
- **Domain:** `quant-ph` / `math-ph` (`7,720` cumulative Lean 4.36.0 theorems)
- **OV=0 Check:** Verified `2612.06131` absent from `radar`, `contributions`, `ledger`, `dispatch/agent_opportunities.json` prior to formalization.

## Exact Mathematical Verification (`verify_qecc_superadditivity.py`)

Executed cleanly under `python -W error` using exact rational (`fractions.Fraction`) and $\mathbb{Q}[i]$ arithmetic (zero floats anywhere):
`CERT_SHA256=33d7136695fb5807d0f27bee2c37d6eba208ad4323b72b4e1e2e935e7a934b55` (`OVERALL: ALL PASS`).

1. **Realification & Circuit Conjugation Homomorphism (`Eqs. 306, 646`):**
   - Verified exact multiplicativity $\mathfrak{R}(U_1 U_2) = \mathfrak{R}(U_1)\mathfrak{R}(U_2)$, adjoint compatibility $\mathfrak{R}(U^\dagger) = \mathfrak{R}(U)^T$, real orthogonality $\mathfrak{R}(U)\mathfrak{R}(U)^T = I_4$, and controlled unitary conjugation $(\tilde K \otimes I_2)(\ket{0}\bra{0}\otimes U + \ket{1}\bra{1}\otimes \overline{U})(\tilde K^\dagger \otimes I_2) = 2\,\mathfrak{R}(U)$ over $\mathbb{Q}[i]$ via exact Pythagorean rotations.
2. **Stabilizer Syndrome Compression & Knill–Laflamme Defect (`Eqs. 281–363, Prop. 1`):**
   - Built an exact 4-qubit ($n=16$) stabilizer code model ($P = \prod_{j=1}^2 (I + X_{A_j}X_{B_j})/2$, rate $r=1/4$, rank $4$) with $k=6$ real orthogonal errors exceeding the quantum Hamming bound ($kr = 3/2 > 1$).
   - Verified $U_1 P U_1 = (\ket{+}\bra{+})^{\otimes 2} \otimes I_4$, isometric encoder relations $J^\dagger J = I_4$, $J J^\dagger = P$, exact error averaging $J^\dagger U_i^\dagger U_j J = \mathfrak{R}(\frac{1}{4}\sum_a Q_{a,i}^\dagger Q_{a,j})$ across all $36$ error pairs, and Cauchy–Schwarz Hamming-excess lower bound $\sum_{i \neq j}\|M_{ij}\|_2^2 \ge 12$.
3. **Zero-Float Rational Taylor Proof of 50-Qubit Nonadditivity (`Thm. 1 & Thm. 2`):**
   - At the 50-qubit parameters ($r = 1/32$, $k = 2^{17} = 131072$, Knill–Laflamme defect $c = 433/1000$), proved via exact truncated rational Taylor bounds:
     - $L(433/1000) < 0.11128648$,
     - $D_b(1/32 \,\|\, 2^{-17}) > 0.22918103$,
     - $2\,\Smin(\Phi_P) - \Smin(\Phi_P \otimes \Phi_P) \ge \frac{D_b(r \| 1/k) - 2 L(c)}{2^{17}} > 5.0415 \times 10^{-8} > 4 \times 10^{-8}$.
   - Confirmed Rényi-2 purity bound ($2 c^2 \approx 0.3750 > D_b$) is strictly insufficient, whereas the sharp $L(c)$ bound closes nonadditivity. Also verified Proposition 1(4) kernel $2t - 3t^2 + t^4 = t(t-1)^2(t+2) \ge 0$ on $[0,2]$.

## Constructive Zero-Axiom Lean 4.36.0 Proof (`QeccSuperadditivity.lean`)

- `20` public `theorem`s verified under `lean -DwarningAsError=true` with `0 sorry`, `0 warnings`, `0 Classical.choice`, `0 Quot.sound`.
- Includes universal algebraic proofs of unitary gate counts (`m(m-1) + m(m+1) = 2m^2`), realification multiplicativity & orthogonality, Prop. 1(4) square-root measurement polynomial identity and nonnegativity (`sqrt_meas_poly_nonneg`), Rényi-2 zero-sum Gram identity, concavity mixed-input extension (`concavity_pure_extension`), and strict 50-qubit gap arithmetic (`fifty_qubit_gap_margin_strict`).
