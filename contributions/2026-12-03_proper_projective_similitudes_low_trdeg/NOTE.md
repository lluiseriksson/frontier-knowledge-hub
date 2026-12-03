# Non-$R$-Trivial Proper Projective Similitudes in Low Transcendence Degree (`arXiv:2612.00405`)

- **Paper:** Karim Johannes Becher & Remi Rasson, *Constructing non-$R$-trivial proper projective similitudes in low transcendence degree* (`arXiv:2612.00405`, University of Antwerp, `math.RA` / `math.NT` / `math.AG`, Dec 2026).
- **Verification Status:** **ALL PASS** — Pure-stdlib zero-float exact algebraic verifier (`49 ms`, SHA-256 `43399e3d9c78460f066eb2f7da380fa0550b3555f2a11c52d8f4dea0fe7632bd`) + **20 / 20** zero-dependency constructive Lean 4.36.0 theorems (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, **`0 Classical.choice`**).

---

## Key New Strengthening, Explicit Matrix Witnesses, and Proof Audit

### 1. Strict Strengthening of Theorem II / `Theorem 5.1` (`T:Sivatski`) to ALL 7 Quadratic Subextensions
In `Theorem II` (`lines 242–248`) and `Theorem 5.1` (`lines 766–806`), the authors show that for $a, b, c \in K^\times$ with $[K(\sqrt{a}, \sqrt{b}, \sqrt{c}) : K] = 8$, the polynomial $p(Z) = Z^4 - 2(a+b)Z^2 + (a-b)^2$ over $E = \mathrm{Frac}(K[X,Y,Z]/(X^2 - cY^2 - p(Z)))$ lies in
$$\left(\N_{E(\sqrt{a})/E}^\ast \cap \N_{E(\sqrt{b})/E}^\ast \cap \N_{E(\sqrt{c})/E}^\ast\right) \setminus E^{\times 2} \cdot \N_{E(\sqrt{a},\sqrt{b},\sqrt{c})/E}^\ast.$$
We prove the **Universal Norm-Composition Identity** (`T4`): for ANY $u, v, x, y, d_1, d_2, p$ with $p = u^2 - d_1 v^2 = x^2 - d_2 y^2$,
$$(u x + p)^2 - (d_1 d_2)(v y)^2 = p(u + x)^2.$$
Combining this with the explicit polynomial norm identities over $K(\sqrt{a})$, $K(\sqrt{b})$, and $K(\sqrt{ab})$ (`T1`–`T3`, `T5`) and $p(Z) = X^2 - c Y^2$ over $E$, we obtain **explicit closed-form norm witnesses for ALL 7 nontrivial quadratic subextensions** $E(\sqrt{d})/E$ ($d \in \{a, b, c, ab, ac, bc, abc\}$), strictly strengthening `Theorem II` / `Theorem 5.1` to:
$$p(Z) \in \left(\bigcap_{1 \neq d \in \langle a, b, c \rangle} \N_{E(\sqrt{d})/E}^\ast\right) \setminus E^{\times 2} \cdot \N_{E(\sqrt{a},\sqrt{b},\sqrt{c})/E}^\ast$$
(verified across `504` exact norm witnesses over `72` conic specializations of `6` triquadratic triples).

### 2. Explicit $6 \times 6$ Proper Similitude Matrix $S \in \mathrm{Sim}^+(\eta_{E'})$ (`T6`–`T10`)
For the 6-dimensional quadratic form $\eta = \langle 1, -bc, -t_1, a t_1, -t_2, ab t_2 \rangle_{K'}$ (`line 787`):
- Exact discriminant (`T9`): $(-1)^{6\cdot 5/2} \det(\eta) = c(ab t_1 t_2)^2 \equiv c \pmod{K'^{\times 2}}$.
- Explicit $6 \times 6$ block-diagonal similitude $S = \mathrm{diag}(M_{bc}, M_a, M_{ab})$ with $2 \times 2$ blocks $M(R, S; \alpha) = \begin{pmatrix} R & \alpha S \\ S & R \end{pmatrix}$ (`T6`–`T8`): satisfies $S^{\mathsf{t}} D_\eta S = p(Z)\, D_\eta$ and $\det(S) = +p(Z)^3$, constructively witnessing $p(Z) \in G^+(\eta_{E'})$!
- Explicit 3-dimensional totally isotropic subspace over $K'(\sqrt{a}, \sqrt{b}, \sqrt{c})$ (`T10`): $(\sqrt{bc}, 1, 0, 0, 0, 0)$, $(0, 0, \sqrt{a}, 1, 0, 0)$, $(0, 0, 0, 0, \sqrt{ab}, 1)$, confirming hyperbolicity of $\eta_{K'(\sqrt{a}, \sqrt{b}, \sqrt{c})}$.

### 3. Constructive Verification of `Lemma 4.5`, `Section 3` Valuation Parity, & Proof-Order Audit
- **`Lemma 4.5` (`multquatsplit-lemma`, `T11`–`T13`):** Proved $(r(2r-1) + r) \equiv 0 \pmod 2$ for all $r$ (ensuring $\disc(\varphi) = \prod c_i \in G$), exact Witt cancellation $b\langle 1, -c' \rangle \perp b\langle c', -c \rangle \simeq b\langle 1, -c \rangle \perp \mathbb{H}$, hyperbolicity of $\vartheta_{K(\sqrt{d})}$, and exhaustively verified $\mathbb{F}_2$-hyperplane existence (`99` cases for $r = 1..5$).
- **`Section 3` (`T14`–`T19`):** Proved a **constructive Hilbert 90 norm-square identity** (`T15`, replacing `[Lam05, VII.3.9]` at `line 405`): if $r^2 - d s^2 = c^2$ and $h = (r+c) + s\sqrt{d}$, then $u = (c/\N(h)) h^2 \in E^\times F^{\times 2}$ (`125` exact cases). Formalized the full mod-4 principal-divisor parity obstruction (`T16`–`T18`) and the Clifford index bound $\ind C \le 2$ (`T19`).
- **Two Manuscript Notes:**
  1. In `Theorem 4.3` (`lines 658–669`), irreducibility of $p(t) = t^4 - 2(a+b)t^2 + (a-b)^2$ and $d \notin M^{\times 2}$ are asserted at `lines 659–661` *before* proving $[K(\sqrt{a}, \sqrt{b}, \sqrt{c}) : K] = 8$ at `lines 666–669` (reordering `lines 666–669` before `line 658` eliminates the forward dependency).
  2. In `Theorem I` (`line 206`) and `Theorem 4.6` (`line 742`), the hypothesis $\ind \Cl(A, \s) \ge 4$ forces $r \ge 3$ (`T20`: $4 \le 2^{r-1} \implies r \ge 3$, so $r \in \mathbb{N}$ implicitly satisfies $r \ge 3$).

---

## Artifacts
- Verifier: [`src/verify_proper_projective_similitudes_low_trdeg.py`](src/verify_proper_projective_similitudes_low_trdeg.py)
- Certificate: [`certificates/proper_projective_similitudes_low_trdeg_cert.json`](certificates/proper_projective_similitudes_low_trdeg_cert.json)
- Lean 4.36.0 proof: [`lean/ProperProjectiveSimilitudes.lean`](lean/ProperProjectiveSimilitudes.lean)
