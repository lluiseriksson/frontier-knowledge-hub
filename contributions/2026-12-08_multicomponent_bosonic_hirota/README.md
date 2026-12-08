# Multicomponent Bosonic Representations & Hirota Bilinear Hierarchies (`arXiv:2612.10908`)

**Paper:** *Multicomponent level $-1$ bosonic realizations of affine and toroidal $\mathfrak{sl}_n$ and Hirota bilinear equations* (Yi Yang, arXiv:2612.10908).

## Verified Mathematical Content

1. **Affine $\widehat{\mathfrak{sl}}_n(\mathbb{C})$ Periodic Matrix Realization (`eq:affine-embedding`) & Kac-Peterson 2-Cocycle:** Exact $\mathbb{Q}$-matrix verification of $\iota_n(X \otimes s^m)$ and $\omega(A,B) = \operatorname{tr}(J_+ [A,B]_0) = m\delta_{m+\ell,0}\operatorname{tr}(XY)$ for $n=2,3$.
2. **Lattice Vertex Superalgebra Cocycle (`eq:lattice-cocycle`):** Exact bimultiplicativity, 2-cocycle condition $\epsilon(u,v)\epsilon(u+v,w) = \epsilon(u,v+w)\epsilon(v,w)$, and supercommutation sign $\epsilon(u,v)\epsilon(v,u) = (-1)^{(u|v)}$ for rank $2N=8$.
3. **Elementary Schur Polynomials & Affine Time Reduction (`thm:affine-time-reduction`):** Exact $\mathbb{Q}[x,y]$ verification of $h_q(x+y)=\sum_{a+b=q}h_a(x)h_b(y)$, $\partial_{x_r} h_q = h_{q-r}$, and annihilation of reduced coordinates $y_{kn_i}^{(i)} - y_{kn_N}^{(N)}$ by $\mathscr{D}_k = \sum_{i=1}^N \partial_{y_{kn_i}^{(i)}}$.
4. **Hirota Bilinear Equations & Explicit Orbit Tau Solutions (`thm:multicomponent-bosonic-modified-gd`, Section 5):** Exact polynomial check of $D_x^a D_y^b$ logarithmic rewrite identities, $\tau_1=x, \tau_0=1$ solving $N=1,n=2$ $k=0,1$ Hirota equations, and scalar orbit tau functions ($\tau_{(q,-q)}, \tau_{(q+1,-q)}, \tau_{(q,-q-1)}, \tau_{(q-1,-q-1)}, \tau_{(q+1,1-q)}$).

## Verification Artifacts

- `verify_multicomponent_bosonic_hirota.py` — Pure-stdlib exact $\mathbb{Q}$ verifier (`python -W error`).
- `lean/MulticomponentBosonicHirota.lean` — 20 constructive `Init`-only Lean 4.36.0 theorems (`ALL_ZERO_BAD` axioms).
