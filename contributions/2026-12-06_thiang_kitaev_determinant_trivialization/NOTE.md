# Proof of Kitaev Determinant Trivialization Conjecture (Thiang, `arXiv:2512.12321`)

- **Cycle:** `960`
- **Date:** `2026-12-06`
- **Paper:** *Proof of Kitaev determinant trivialization conjecture* (`Steinberg_Kitaev_June_2026_arXiv_final.tex`)
- **Author:** Guo Chuan Thiang
- **ArXiv:** `2512.12321` (`math.FA`, `cond-mat.mes-hall`, `math-ph`)
- **Primary Lemma:** `thiang_kitaev_determinant_trivialization`
- **Verification:** `OVH Python (verify_thiang_kitaev_determinant_trivialization.py, -W error) + Lean 4.36.0 (ThiangKitaevDeterminantTrivialization.lean, 20 theorems, -DwarningAsError=true, 0 omega, 0 bad axioms)`

## Key Theorems
1. **Kitaev Determinant Trivialization (`Theorem thm:Kitaev.vanishing`):**
   If invertible bounded Hilbert-space operators $U, V \in \mathcal{L}^\times(\mathcal{H})$ satisfy Kitaev's condition $(U - \mathbf{1})(V - \mathbf{1}) \in \mathcal{L}^1$ and $(V - \mathbf{1})(U - \mathbf{1}) \in \mathcal{L}^1$ (without requiring $(U^* - \mathbf{1})(V - \mathbf{1}) \in \mathcal{L}^1$), then the multiplicative commutator $U V U^{-1} V^{-1}$ is determinant class and has unit Fredholm determinant:
   $$\det(U V U^{-1} V^{-1}) = 1.$$
2. **Steinberg $K_2$ Algebraic Reduction (`Proposition prop:algebraic.step`, `eqn:algebraic.simplification`):**
   Applying non-commutative $3 \times 3$ / $2 \times 2$ Steinberg elementary matrix relations $e_{ij}(S)e_{jk}(T) = e_{ik}(ST)e_{jk}(T)e_{ij}(S)$ reduces the stabilized determinant to a $2 \times 2$ commutator of exponentials $e^A e^B e^{-A} e^{-B}$ with nilpotent $A = E_{12}(U - \mathbf{1})$, $B = E_{21}(V - \mathbf{1})$ ($A^2 = B^2 = 0$).
3. **Pincus–Helton–Howe + Lidskii Completion (`eqn:algebraic.simplification.and.HH`):**
   Because $[A, B] = \mathrm{diag}((U-\mathbf{1})(V-\mathbf{1}), -(V-\mathbf{1})(U-\mathbf{1}))$ is trace class by Kitaev's condition, Helton–Howe–Pincus gives $\det^{(2)}(e^A e^B e^{-A} e^{-B}) = \exp(\mathrm{Tr}[A,B])$, and Lidskii's trace theorem yields $\mathrm{Tr}(AB) = \mathrm{Tr}(BA)$, forcing $\det(UVU^{-1}V^{-1}) = 1$.
