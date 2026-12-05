# Cycle #557 — On the Orthogonal Group of Quadratic Modules

- **arXiv:** [`2611.34787`](https://arxiv.org/abs/2611.34787) ([math.NT] / [math.RT] / [math.QA])
- **Authors:** Hannes Knötzele (Universität Hamburg), Sven Möller (Universität Hamburg / Maynooth University)
- **Domain:** Quadratic Forms / Henselian Local Rings / Orthogonal Groups / Discriminant Forms
- **Slug:** `orthogonal_group_quadratic_modules`

## Paper Summary & Computational Audit Findings

Knötzele and Möller classify conjugacy classes of coprime-order isometries of regular quadratic modules $(M, q)$ over Artinian/Henselian local rings $A$ with finite residue field $k = \mathbb{F}_p$ of odd characteristic, and transfer the classification via $p$-primary & homocyclic orthogonal splittings to odd-order discriminant forms $(\Gamma, q)$:

1. **Henselian Parametrisation (`Thm. 4.21`, `Constr. 4.24`):**
   - Automorphisms of order $N$ with $p \nmid N$ over complete local rings admit minimal polynomials $\mu_\phi \mid (T^N - 1)$ (`Thm. 3.16`), which factor uniquely into canonical Hensel lifts: degree-1 factors $T \mp 1$ ($h_\pm = \ker(\phi \mp \mathrm{id})$), self-reciprocal type-I factors $P_i$ ($\deg P_i \ge 2$, realized by involution traces $\operatorname{tr}_{E/A}$), and conjugate type-II pairs $Q_j Q_j^*$ (realized by hyperbolic modules $\operatorname{Hyp}(A[T]/(Q_j))$).
   - Equivalence of regular Hermitian modules (`Thm. 4.10`) and Witt-ring isomorphism $\mathrm{Wq}(A) \cong \mathrm{Wq}(k)$ reduce conjugacy classes to polynomial invariants, multiplicities, and Witt/rank compatibility.
2. **Fixed-Point-Free Groups & Algorithmic Counting (`Thm. 5.10`, `Ex. 4.23, 4.26, 4.30`):**
   - For $N > 2$ generating a fixed-point-free cyclic group $\langle \phi \rangle$, $h_\pm = 0$, every canonical Hensel lift has exact order $N$, and $|M| = |A|^{\operatorname{rank}_A M}$ is always a square (`even` rank).
   - By Meyn's criterion, an irreducible degree-$2d$ polynomial over $\mathbb{F}_q$ is self-reciprocal iff its order divides $q^d + 1$, giving $\varphi(N)/(2d)$ polynomials per level $N > 2$.
3. **Concrete Transcription Erratum Flagged (`Ex. 4.23`, `ll. 2099–2108`):**
   - In the worked $p = 7$ table for type-I degree-2 self-reciprocal polynomials:
     - For $P(T) = 1 + T^2$, the printed companion matrix is $\begin{bmatrix} 0 & 6 \\ 1 & 4 \end{bmatrix}$ instead of $\begin{bmatrix} 0 & 6 \\ 1 & 0 \end{bmatrix}$. Crucially, $\begin{bmatrix} 0 & 6 \\ 1 & 4 \end{bmatrix}$ has trace $4 \not\equiv 0$ and fails $C^T \lambda C \equiv \lambda \pmod 7$ for $\lambda = \operatorname{diag}(2, 2)$ ($2\cdot 6^2 + 2\cdot 4^2 = 104 \equiv 6 \not\equiv 2 \pmod 7$), whereas $\begin{bmatrix} 0 & 6 \\ 1 & 0 \end{bmatrix}$ preserves $\lambda$ with order $4$.
     - Correspondingly, the middle column ($P = 1 + 3T + T^2$) prints $\begin{bmatrix} 0 & 6 \\ 1 & 3 \end{bmatrix}$ instead of $\begin{bmatrix} 0 & 6 \\ 1 & 4 \end{bmatrix}$ (having shifted the $(2,2)$ entry left from column 2 to column 1 and copied column 3's entry $3$).
   - By contrast, the $\mathbb{Z}/343\mathbb{Z}$ Hensel lifts ($Q = T^3 + 64T^2 + 32T + 342$, $Q^* = T^3 + 311T^2 + 279T + 342$), the $6 \times 6$ order-57 fixed-point-free block isometry in `Sec. 5.2`, the $\mathbb{Z}/49\mathbb{Z}$ order-3/order-6 lifts (`Ex. 4.26`), and the full counting table (`Ex. 4.30`) all pass exact verification.

## Verification Artifacts

- [`OrthogonalGroupQuadraticModules.lean`](OrthogonalGroupQuadraticModules.lean): 20 zero-axiom constructive Lean 4.36.0 theorems (`-DwarningAsError=true`, `#print axioms` audited: `0 sorry`, `0 Classical.choice`, `0 Quot.sound`) formalizing quadratic bilinear polarity & universal isometry preservation, involution-trace symmetry $\tau(x\sigma(y)) = \tau(y\sigma(x))$, exact canonical Hensel lifts modulo $343$ and $49$, universal $2\times 2$ hyperbolic pairing $(A x)^T (A^{-T} y) = x^T y$, explicit $3\times 3$ matrix identity $C(Q)^T (C(Q)^{-1})^T \equiv I_3 \pmod{343}$, verification of corrected $p=7$ companion matrices vs refutation of the printed `Ex. 4.23` typo, FPF even-rank square order proof, and discriminant partition checks.
- [`verify_orthogonal_group_quadratic_modules.py`](verify_orthogonal_group_quadratic_modules.py): Pure-stdlib exact modular-arithmetic verifier (`python3 -W error`, zero floats) independently confirming all Hensel lifts mod $343$ and $49$, testing $C^T \lambda C \equiv \lambda$ across `Ex. 4.23` and `Sec. 5.2`, and exhaustively enumerating self-reciprocal & non-self-reciprocal irreducible polynomials over $\mathbb{F}_3, \mathbb{F}_5, \mathbb{F}_7, \mathbb{F}_{11}, \mathbb{F}_{13}$ matching `Ex. 4.30`.
