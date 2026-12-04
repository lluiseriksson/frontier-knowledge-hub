# Cycle #386 — arXiv:2611.41487: Multiplication from Comultiplication in Modified Quantum Groups

- **Authors:** Jiepeng Fang and Xuhua He
- **Target:** `arXiv:2611.41487` (`math.QA`) — *Multiplication from comultiplication in modified quantum groups*
- **Contribution Directory:** `contributions/2026-12-04_modified_quantum_groups/`
- **Verifier:** `verify_modified_quantum_groups.py` (pure Python stdlib, **zero floats**, exact $\mathbb{Z}[v, v^{-1}]$ / $\mathbb{Q}(v)$ Laurent arithmetic, Lusztig bilinear form in truncated $\mathbb{Q}[[v^{-1}]]$, exact divided-power quantum group straightening and thickened $\dot{\tilde{\mathbf{U}}}$ coproduct extraction)
- **Formalization:** `ModifiedQuantumGroups.lean` (`20` constructive Lean 4.36.0 theorems, `0 sorry`, `0 warnings`, `0 Classical.choice`)

## Verified Components

1. **Quantum Integers, Binomials & Twisted Tensor Product (`Sec. 1`):**
   - Exact bar-invariance and Laurent polynomial integrality $\in \mathbb{N}[v,v^{-1}]$ for $[n]$, $[m]!$, and Gaussian binomials $\begin{bmatrix} m \\ l \end{bmatrix}$ (`n <= 12`).
2. **Negative Part Thickening & Almost-Orthonormal Norm Stabilization (`Prop. prop:half`, `Lem. lem:sep`):**
   - Exact twisted tensor product $(x_1\otimes x_2)(y_1\otimes y_2) = v^{|x_2|\cdot |y_1|} x_1 y_1 \otimes x_2 y_2$ and truncated $\mathbb{Q}((v^{-1}))$ norm `(b \theta_N b', b \theta_N b') \in 1 + v^{-1}\mathbb{Q}[[v^{-1}]]` convergence as $N$ grows ($N = 1, 2, 3, 4$) for concrete canonical basis elements of $\mathbf{f}(A_2) \hookrightarrow \tilde{\mathbf{f}}(A_4)$.
   - Exact verification of $(Id \otimes p)\, r(b \theta_N b') = v^{|\theta_N|\cdot |b'|} (bb') \otimes \theta_N$.
3. **Rank-One $A_1 \hookrightarrow A_2$ Divided-Power Multiplication & Thickened Coproduct (`Eq. eq:rank-one-divided`, `Eq. eq:mixed-square`):**
   - Exact commutation straightening in $\dot{\mathbf{U}}(\mathfrak{sl}_2)$ for `(E_i^{(2)} 1_0)(F_i^{(2)} 1_4)` (terms $F_i^{(2)} E_i^{(2)} 1_4$, $[4] F_i E_i 1_4$, $\begin{bmatrix}4\\2\end{bmatrix} 1_4$) and `(E_i F_i 1_{-2})^2` (`[2]^2 E_i^{(2)} F_i^{(2)} 1_{-2} + [4] E_i F_i 1_{-2}`).
   - Direct extraction of the $H_4 = E_{i'}^{(4)} F_{i'}^{(4)} 1_0$ factor from $\dot{\Delta}_{\tilde\zeta',0}(\dot b \star \dot b')$ in $\dot{\tilde{\mathbf{U}}}(A_2)$, matching all structure constants term-for-term.
4. **Type $A_2 \hookrightarrow A_4$ Nine-Term Canonical Basis Identity (`Eq. eq:a2-product`, `Eq. eq:a4-coproduct`):**
   - Exact straightening in $\dot{\mathbf{U}}(A_2)$ proving $(E_i^{(2)} F_j^{(2)} 1_{(-2,2)})(E_j^{(2)} F_i^{(2)} 1_{(4,-4)})$ expands into all 9 canonical basis terms with coefficients $1, [2], [3]!, \begin{bmatrix}4\\2\end{bmatrix} \in \mathbb{N}[v,v^{-1}]$, plus exact weight-module evaluation confirming `(Id \otimes H_2^*) \dot{\Delta}_{\tilde\zeta',0}(\dot b \star \dot b')` in $A_4$ matches all 9 terms.
5. **Converse Counterexample in $\dot{\mathbf{U}}(\mathfrak{sl}_2)$ (`Sec. 5.3`):**
   - Verified $\dot{\Delta}_{0,0}(E_i^{(2)} 1_0)$ has non-bar-invariant coefficient $v \ne \bar v = v^{-1}$, proving not every canonical basis comultiplication structure constant is a multiplication constant.
