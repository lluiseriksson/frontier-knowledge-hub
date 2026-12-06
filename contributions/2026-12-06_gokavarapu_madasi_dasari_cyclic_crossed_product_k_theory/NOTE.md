# Cyclic Crossed-Product Envelopes and Arity-Detecting Relative $K$-Theory of Automorphism-Derived $n$-Ary Algebras (Gokavarapu–Madasi–Dasari, `arXiv:2512.11102`)

- **Cycle:** `961`
- **Date:** `2026-12-06`
- **Paper:** *Cyclic crossed-product envelopes and arity-detecting relative $K$-theory of automorphism-derived $n$-ary algebras* (`main__4_.tex`)
- **Authors:** Chandrasekhar Gokavarapu, Sajani Lavanya Madasi, Madhusudhana Rao Dasari
- **ArXiv:** `2512.11102` (`math.RA`, `math.KT`)
- **Primary Lemma:** `gokavarapu_madasi_dasari_cyclic_crossed_product_k_theory`
- **Verification:** `OVH Python (verify_gokavarapu_madasi_dasari_cyclic_crossed_product_k_theory.py, -W error) + Lean 4.36.0 (GokavarapuMadasiDasariCyclicCrossedProductKTheory.lean, 20 theorems, -DwarningAsError=true, 0 omega, 0 bad axioms)`

## Key Theorems
1. **Endpoint-Anchored All-Slot Cyclic Crossed-Product Envelope (`eq:intro-envelope`):**
   For $m = n - 1$, a unital associative $k$-algebra $A$, $\sigma \in \mathrm{Aut}_k(A)$, and $c \in A^\times$ satisfying $\sigma(c) = c$ and $\sigma^m = \mathrm{Ad}_c$, the Hosszú–Gluskin $n$-ary product $[a_0,\dots,a_m]_{\sigma,c} = a_0\sigma(a_1)\cdots\sigma^{m-1}(a_{m-1})ca_m$ has endpoint-anchored all-slot envelope
   $$\mathsf{U}^{\mathrm{an}}_c(A, \sigma, n) \cong (A \otimes_k A^{\mathrm{op}})\langle u \rangle / \bigl(u x - \sigma^e(x) u,\, u^m - c \otimes (c^{-1})^{\mathrm{op}}\bigr).$$
2. **Permutation-Algebra Orbit–Stabilizer Decomposition (`eq:intro-orbit`, `eq:intro-dx`):**
   For $c = 1$ and $A = k^X$ with $C_m$-action decomposing into orbits $C_m / H_\alpha$ of lengths $\ell_\alpha = [C_m : H_\alpha]$, $\mathsf{U}^{\mathrm{an}}(k^X, \sigma, n) \cong \prod_{O \in (X \times X)/C_m} M_{|O|}(k\mathrm{Stab}(x_O))$, where each orbit pair $(\alpha, \beta)$ yields $\gcd(\ell_\alpha, \ell_\beta)$ diagonal orbits of length $\mathrm{lcm}(\ell_\alpha, \ell_\beta)$, stabilizer $H_\alpha \cap H_\beta$, and global boundary invariant $d_X = \gcd\{|O|\} = \gcd_\alpha \ell_\alpha = [C_m : \langle H_\alpha \rangle]$.
3. **Dimension-Defect Fibre & Arity Recovery (`eq:intro-dimension-defect`, `eq:intro-boundary`):**
   The homotopy fiber of the forgetful $K$-theory functor $F_m \colon \mathcal{M}_m \to \mathrm{Vect}_k^{\mathrm{fd}}$ satisfies $\mathrm{hofib}(\mathbf{K}(F_m)) \simeq \mathbf{K}(k)^{m-1} \times \Omega \mathbf{K}(k; \mathbb{Z}/m)$ for regular $X = C_m$, recovering the arity $n = m + 1$ via $\pi_{-1}\mathrm{hofib}(\mathbf{K}(F_m)) \cong \mathbb{Z}/m$.
