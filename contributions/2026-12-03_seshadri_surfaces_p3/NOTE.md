# Maximal Multipoint Seshadri Constants on Very General Surfaces in $\mathbb{P}^3$ (`arXiv:2612.00688`)

- **Paper:** Xiang-Zhi Cao, *Maximal multipoint Seshadri constants on very general surfaces in projective three-space* (`arXiv:2612.00688`, `math.AG`, Dec 2026) — proves $\varepsilon(\mathcal{O}_{X_d}(1); r) = \sqrt{d/r}$ for EVERY integer $d \ge 4$ and EVERY integer $r \ge 1$ on a very general smooth surface $X_d \subset \mathbb{P}^3$.
- **Verification Status:** **ALL PASS** — Pure-stdlib zero-float exact algebraic & power-series verifier (`OVERALL: ALL PASS`, `53 ms`, SHA-256 `e80bad60e6acf97af1eef7c210fc03efdae2271f52dbd723e8e57492d7e7c80a`) + **20 / 20** zero-dependency constructive Lean 4.36.0 theorems (`-DwarningAsError=true`, `3.28 s`, `0 sorry`, `0 warnings`, **`0 Classical.choice`**, `5` axiom-free `[]`).

---

## Two Structural Strengthenings & Complete Formal Audit

### 1. NEW Unified `Proposition 7.1` for ALL $d \ge 4$ (Eliminating the Dependency on Rollenske's Theorem C) (`T9`–`T11`)
In `Section 7` (`prop:odd`, `lines 295–326`), Cao states the explicit $\mathbb{P}(1,1,2)$ one-point cover $X_0 = \{v^d + P(x, y, yv - u^2) = 0\}$ only for **odd** $d \ge 5$, relying on Rollenske's Theorem C (`Sec. 9`, `line 420`) for even $d = 4, 6, 8, \dots$. We prove that the **exact same single construction works uniformly for ALL integers $d \ge 4$ (both even and odd!)**:
- Exact closed forms (`T9`): $n_{2k+1}(1,2) = (k+1)(k+2)$ and $n_{2k}(1,2) = (k+1)^2$.
- For ALL $d \ge 4$, $n_d(1,2) - 1 \ge 2d$ AND $2d \ge 8$ (`T10`), with exact tightness $n_4(1,2) - 1 = 8 = 2 \cdot 4$ at $d = 4$ and sharp failure $n_3(1,2) - 1 = 5 < 6$ at $d = 3$ (`T11`).
- Verified by exact truncated bivariate power-series inversion of $(z + u^2)^d + (z - \psi(x))J(x,z) = 0$ over $\mathbb{Q}[[x,u]]$ for ALL $d = 4..11$, confirming $\operatorname{init}_w(f^* P) = -u^{2d}$.

### 2. NEW Extended `Proposition 7.2` Tight Family on $\mathbb{P}(1,1,2)$ — Reducing $\mathbb{P}(1,2,3)$ Cases from 5 to 3 (`T12`–`T13`)
In `Section 7` (`prop:65`, `lines 328–350`), Cao uses the cover $X_0 = \{v^d + P(x, y, yx - u^2) = 0\} \to \mathbb{P}(1,1,2)$ only for $(6, 5)$. We prove (`T12`–`T13`) that for **every even $d = 2k$ ($k \ge 3$) and $r = k + 2$**, this exact same $\mathbb{P}(1,1,2)$ construction hits the interpolation ceiling with **exact tightness**:
$$n_{2k}(1,2) - 1 = k(k + 2) = \frac{dr}{2} \ge 8,$$
using **pure integer weights $(1, dr/2)$** (no $\mathbb{P}(1,2,3)$ and no rational-weight Proposition 4.3 of Rollenske!). In particular, **two of the five pairs in `Prop. 8.1`** — namely **`(8, 6)`** ($q = 24 = n_8(1,2)-1$) and **`(10, 7)`** ($q = 35 = n_{10}(1,2)-1$) — are already solved on $\mathbb{P}(1,1,2)$, reducing the truly $\mathbb{P}(1,2,3)$-dependent pairs to **only 3 pairs: `(7,6), (8,7), (9,7)`**!

### 3. Complete Verification of Every Lemma, Local Cover, and Universal Total Coverage (`T1`–`T8`, `T14`–`T20`)
- **`Lemma 2.2` (`T1`–`T3`):** Universally proved $\gcd(a\alpha, b\beta) \mid ab$, $e \cdot f_{\mathrm{res}} = ab$, and volume-bound preservation $(\alpha\beta)(ab H^2) = (a\alpha)(b\beta) H^2$, plus `13,104` grid checks and all 14 cover specs.
- **`Lemma 3.2` (`T4`–`T5`):** Universally proved $(v, u^r)^m = \{w \ge rm\}$ and flat-family rank $2 \sum_{j=0}^{m-1} r(m-j) = rm(m+1)$, plus direct $\mathbb{Q}$-rank checks on $\mathbb{Q}[u,v]/(v, P_t(u))^3$ at $t \in \{0, 1, -2\}$.
- **`Lemma 4.1` & `Lemma 4.2` (`T6`–`T7`):** Universally proved ceiling inequality $p \lceil q/p \rceil \ge q$ AND **exact uniqueness of the exponent collision** $(0, 1) \leftrightarrow (\lfloor d/a \rfloor, 0)$ under $y = x^{\lfloor d/a \rfloor}$ for ALL $1 \le a \le b \le d$, plus exact full-rank $\mathbb{Q}$-Vandermonde/transverse-derivative matrices.
- **`Prop. 5.1`, `Prop. 6.1`, `Prop. 8.1`, `Theorem 1.1`, `Cor. 9.1` (`T8`, `T14`–`T20`):** Verified `Prop. 5.1` equivalence $dr \le \binom{d+2}{2}-1 \iff 2r \le d+3$, exact classification of the 7 ordinary gaps (`T18`), **universal total coverage for ALL $d \ge 4, r \ge 1$ (`T19`)**, exact truncated power-series check of all 5 $\mathbb{P}(1,2,3)$ covers confirming $w(B) > 6$ and $\operatorname{init}_w(f^*P) = -u^{6d}$ (`T14`–`T16`), and non-square irrational nef ray certificates for all 9 featured products (`T20`). (Minor editorial note: source `lines 30–33, 459–460` retain unused submission template comments.)

---

## Artifacts
- Verifier: [`src/verify_seshadri_surfaces_p3.py`](src/verify_seshadri_surfaces_p3.py)
- Certificate: [`certificates/seshadri_surfaces_p3_cert.json`](certificates/seshadri_surfaces_p3_cert.json)
- Lean 4.36.0 proof: [`lean/SeshadriSurfacesP3.lean`](lean/SeshadriSurfacesP3.lean)
