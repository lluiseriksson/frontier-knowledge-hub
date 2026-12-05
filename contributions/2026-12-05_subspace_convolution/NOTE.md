# arXiv:2611.13134 — A Fast Algorithm for Subspace Convolution

- **Authors:** Shlomo A. Perles, Omri Weinstein
- **arXiv:** `2611.13134` (`cs.DS`, Nov 2026)
- **Role in Hub:** Algebraic $O_q(N_q \log N_q)$-time algorithms for the subspace zeta/Möbius transforms, hyperplane-cut Fourier diagonalization, span convolution, exact-span subset counting, Grassmann intersection-kernel multiplication, and rank-decomposition graph coloring over $\mathbb{F}_q^n$.

## Exact Verified Highlights
1. **Gaussian $q$-Binomial & Goldman–Rota Cutoff Recurrences:**
   - Verified Pascal recurrence and annihilator symmetry $|\Gr(n,r)|_q = |\Gr(n,n-r)|_q$ for $q \in \{2,3,5\}$ and Galois counts $N_2(0..6) = [1, 2, 5, 16, 67, 374, 2825]$, $N_3(0..6) = [1, 2, 6, 28, 212, 2664, 56632]$.
   - Proved exact Goldman–Rota cutoff identity $M_q(n,k) = M_q(n-1,k) + M_q(n-1,k-1) + (q^{n-1}-1)M_q(n-2,k-1)$ and budget-slack inequality $M_q(n,k) \ge 2 M_q(n-1,k)$ across all $n \le 6, k \le n$, plus general Nat identity $n k - (n-1)(k-1) = n + k - 1$.
2. **Hyperplane-Cut $\mathbb{F}_2$-Fourier Diagonalization (`Theorem 1`, `Lemma crossing`, `Lemma affine`):**
   - Enumerated all **16** subspaces of $\mathbb{F}_2^3$ (`1+7+7+1`) and **67** subspaces of $\mathbb{F}_2^4$ (`1+15+35+15+1`).
   - Verified $Z_3 Z_3^{-1} = I_{16}$ in exact $\mathbb{Z}$ and confirmed Theorem 1's hyperplane cut + coset Fourier transform `g0(D) + F^{-1} diag(Z_{n-1}, Z_{n-2}, ..., Z_{n-2}) F f1` agrees entry-by-entry with direct Zeta summation on BOTH $\mathbb{F}_2^3$ (`16` entries) and $\mathbb{F}_2^4$ (`67` entries).
3. **Span Convolution & Exact Span Counting (`Theorem span-count`):**
   - Verified $\sum_{U+V=W} f(U)g(V) = Z_3^{-1}((Z_3 f) \odot (Z_3 g))(W)$ across all 16 subspaces of $\mathbb{F}_2^3$ and checked all $2^5 = 32$ subsets of `{0, e0, e1, e2, e0^e1}` match $Z_3^{-1}(U \mapsto 2^{a(U)})$.
4. **Grassmann Kernel Double-Counting (`eq:two-transforms`) & Cyclotomic Ring (`sec:arithmetic`):**
   - On $J_2(4, 2)$ (`35` subspaces, $a_{\mathrm{dist}} = 2^{-\mathrm{dist}}$), solved `c = [1/4, 1/4, 0]` over $\mathbb{Q}$ and confirmed `Z_{4,2}` $\circ$ `diag(c)` $\circ$ `Z_{4,2}^T` reproduces $(Kf)(U)$ on all **35** vertices.
   - Verified $\mathbb{Z}[t]/(1 + t + \dots + t^{p-1})$ Fourier orthogonality for $p \in \{2,3,5\}$.

## Artifacts
- `verify_subspace_convolution.py` — Pure-stdlib zero-float rational/integer verifier (`OVERALL: ALL PASS`, `CERT_SHA256=65a7c77c95e59db2716ea8b886f034c26f1879ad21a1c0351ee778370ebbb899`).
- `SubspaceConvolution.lean` — 20 constructive zero-axiom Lean 4.36.0 theorems (`0 sorry`, `0 warnings`, `0 Classical.choice`, `0 Quot.sound`).
