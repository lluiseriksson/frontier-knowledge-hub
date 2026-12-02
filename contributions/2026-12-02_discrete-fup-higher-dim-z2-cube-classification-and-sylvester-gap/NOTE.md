# Discrete Fractal Uncertainty Principle in Higher Dimension (`arXiv:2612.01951`): Exact $\mathbb{Z}_2^3$ No-Orthogonality Classification, Spectral-Gap Sylvester Certificate & Lean 4.36.0 Formalization

- **Original Paper:** Zhirui Li & Hong Zhang (Qiuzhen College, Tsinghua University), *Discrete FUP for Cantor sets in higher dimension*, [arXiv:2612.01951](https://arxiv.org/abs/2612.01951) (Dec 2026).
- **Hub Attribution & License:** The higher-dimensional discrete FUP equivalence (`thm:main theorem`), anisotropic peeling lemma (`thm:peeling`), and subspace multiplier argument are explicitly credited to Li & Zhang. Independent exact-$\mathbb{Q}$ 3D discrete-Fourier classification, Sylvester minor certificate, and zero-`Classical.choice` Lean 4.36.0 formalization are contributed by Lluis Eriksson (`editor@airr.science`, MIT for code/Lean, CC-BY-4.0 for notes).

## 1. Verified Results (`n = 3`, $G_k = (\mathbb{Z}/2\mathbb{Z})^3$)

1. **Sub-Multiplicativity $\implies$ Exponential FUP Decay (`eq. 1.3`):**
   - Proved universally in Lean 4 that $f(k+1) \cdot s \le f(k) \cdot r$ implies $f(k) \cdot s^k \le f(0) \cdot r^k$ for all $k \in \mathbb{N}$.
2. **Constructive Necessity Witness (`Theorem 1.1` in $n = 3$):**
   - Certified in Lean 4 (`0 Classical.choice`) that for orthogonal shifted subtori $A = p + W = \{4, 5, 6, 7\}$ and $B = q + V = \{3, 7\}$ in $\mathbb{Z}_2^3$, the character-modulated indicator $u(x) = (-1)^{\langle q, x \rangle} \mathbf{1}_A(x)$ concentrates 100% of its Walsh–Hadamard Fourier energy ($32 = 8 \cdot \|u\|_2^2$, zero leakage outside $B$) inside $B$, forcing $\|\mathbf{1}_B \mathcal{F}_{\mathbb{Z}_2^3} \mathbf{1}_A\| = 1$.
3. **Constructive 3D Sufficiency Spectral-Gap Certificate & Complete $\binom{8}{4} = 70$ Classification:**
   - For the non-orthogonal 3D alphabet $A = B = \{0, 1, 2, 4\}$ (origin + 3 basis vectors), certified via zero-axiom Sylvester principal minors (`7, 33, 119, 49 > 0` for $16(\frac{15}{16}I - G_0)$) that $\|\mathbf{1}_A \mathcal{F}_{\mathbb{Z}_2^3} \mathbf{1}_A\|^2 < \frac{15}{16} < 1$, yielding exponential FUP decay for all $k \ge 1$.
   - Exhaustively classified all $\binom{8}{4} = 70$ symmetric 4-element alphabets $A = B \subset \mathbb{Z}_2^3$ via exact rational $LDL^\top$ checks: **exact 6 self-orthogonal affine planes** (even-weight normals $\{3, 5, 6\}$, where $W^\perp \subset W$) achieve norm `1`, while ALL **64 remaining alphabets** (8 non-self-orthogonal affine planes with exact $\lambda_{\max} = 1/2$, plus all 56 non-affine subsets) satisfy $\lambda_{\max} \le 15/16 < 1$!

## 2. Independent Verification Artifacts

- **Zero-float Python verifier:** `src/verify_discrete_fup_higher_dim.py` — `python -W error`, `AST_AUDIT: 0/0/0`, `SHA256-16: 6b2cf19e618efd35`, `OVERALL: ALL PASS`.
- **Lean 4.36.0 formalization:** `lean/DiscreteFUPHigherDim.lean` — `lean -DwarningAsError=true`, `4/4` theorems (`0 sorry`, `0 warnings`, `0 Classical.choice`, `1` axiom-free), `1.03s`.
