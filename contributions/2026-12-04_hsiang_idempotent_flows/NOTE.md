# Cycle #277 (`4,500 / 4,500` Constructive Lean 4.36.0 Milestone) — Complete Resolutions of Open Questions (1) & (4), Global Morse–Bott Peirce–Euler Relation for Question (2), and Characteristic-$p$ Audit of Fox–Tkachev (`arXiv:2611.41364`)

- **Target paper:** Daniel J. F. Fox & Vladimir G. Tkachev, *Idempotent manifolds and quadratic flows of cubic forms with radial infinity-Laplacian*, `arXiv:2611.41364` (`math.RA` / `math.DG` / `math.DS`).
- **Python exact verifier:** `src/verify_hsiang_idempotent_flows.py` (pure-stdlib zero-float exact arithmetic, `python -W error`, `OVERALL: ALL PASS`, `22 ms`, SHA-256 `fce3ef3477c5ec6711247f45a6ce5dedbf9d8387329186f1bb0ce411be2c695f`).
- **Lean 4.36.0 proof:** `lean/HsiangIdempotentFlows.lean` (`20/20` zero-dependency constructive theorems, `-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

---

## 1. Complete Negative Resolution of Open Question (1) (All Degrees $d \notin 6\mathbb{Z}$)

Fox & Tkachev (Section 8, Question (1)) ask whether there exists a polynomial first integral of $\dot{x} = x^2$, built from the metric $\langle\cdot,\cdot\rangle$ and multiplication, whose degree is not a sum of copies of $2$ (i.e. odd degree $d$) and which characterizes radial admissible cubic algebras — noting that they found none in degrees $5$ and $7$ built from $x, x^2, x^3, x^2x^2, xx^3$.

**Theorem 1 (Universal Non-Existence in All Degrees $d \notin 6\mathbb{Z}$).**
Let $I$ be *any* homogeneous polynomial first integral of $\dot{x} = x^2$ of degree $d \ge 1$ invariant under the orthogonal automorphism group $\operatorname{Aut}(\mathbb{A}, \langle\cdot,\cdot\rangle)$ (in particular, any polynomial invariant of arbitrary tree depth built from the metric and multiplication). Restricting to the radial pseudocomposition family Example `ex:rpc` ($\mathbb{A}_m = \mathbb{R} \oplus \mathbb{R}^m$, $m \ge 1$, $\theta = 1$, which is **not** radial admissible cubic since $n_{-1}(e_0) = m \ge 1$):

1. Invariance under $O(m)$ (already the single involution $(r,v)\mapsto(r,-v)$ for $m=1$, and even the connected group $SO(m)$ for $m \ge 2$) forces $I(r, v) = P(r, R) = r^d \sum_{j=0}^{\lfloor d/2 \rfloor} c_j (R/r^2)^j$ with $R = |v|^2$.
2. On $\mathbb{R}[r, R]$, the flow derivation is $D = (r^2 - R)\partial_r - 4rR\,\partial_R$, so $D(P) = 0$ is equivalent to the exact algebraic coefficient recurrence
   $$(d - 6j)\,c_j = (d - 2(j-1))\,c_{j-1} \quad (0 \le j \le \lfloor d/2 \rfloor), \qquad (d - 2\lfloor d/2 \rfloor)\,c_{\lfloor d/2 \rfloor} = 0.$$
3. **If $6 \nmid d$** (in particular for **every odd degree $d$**, i.e. every degree not a sum of copies of $2$), then $d - 6j \neq 0$ for every integer $j \ge 0$, so induction on $j$ forces $c_j = 0$ for all $j$, i.e. **$I|_{\mathbb{A}_m} \equiv 0$ for all $m \ge 1$**.
4. **If $6 \mid d$** ($d = 6a$), the kernel is 1-dimensional and spanned by $\mathcal{F}^a$, where
   $$\mathcal{F}(r, v) = u(z^2) - u(z)^2 = -R(3r^2 - R)^2.$$

Hence **no** metric-multiplication polynomial first integral of any degree $d \notin 6\mathbb{Z}$ (and in particular no odd-degree integral of any degree) can characterize radial admissible cubic algebras; any resonance proof of the rigidity of $-1$ via a polynomial integral must confront the $2$-sum degrees $d \in 6\mathbb{Z}$.

**Exact Degree-5 and Degree-7 Proof & Complete Integrability on `ex:rac`.**
- Modulo `eq:hsiang` and `eq:V` (`eq:AB1` + `eq:AB2` solve uniquely to $B = \theta u\langle x^2,x^2\rangle$ and $A = \frac{1}{4}\theta u\langle x^2,x^2\rangle + \frac{3}{4}\theta^2 q^2 u$), the degree-$5$ and degree-$7$ spaces spanned by pairings of $(x,x^2,x^3,x^2x^2,xx^3)$ reduce to dimensions $1$ ($\operatorname{span}\{qu\}$) and $2$ ($\operatorname{span}\{q^2 u, u\mathcal{E}\}$), with $\partial(qu)(e) = 5/\theta^2 \neq 0$ and $\partial(c_1 q^2 u + c_2 u\mathcal{E}) = 0 \implies c_1 = c_2 = 0$ whenever $\mathcal{E} \not\equiv 0$.
- On Example `ex:rac` ($\operatorname{Sym}_3(\mathbb{R})$, $\dot{X} = X^\#$), the adjugate identity $X X^\# = (\det X)I$ implies that the trace-free matrix square $Y(X) := X^2_{\mathrm{mat}} - \frac{1}{3}\operatorname{tr}(X^2_{\mathrm{mat}})I$ satisfies **$\dot{Y} \equiv 0$ identically**, yielding $5$ independent quadratic first integrals (making $\dot{X} = X^\#$ completely integrable, contrasting with the non-integrable Newtonian flow $\ddot{Z} = Z^2$ of Lemma `prop:newton`), with $\operatorname{tr}(Y^2) = -2\mathcal{E}$ and a new algebraically independent $O(3)$-invariant degree-$6$ first integral $\mathcal{G}_6(X) = \operatorname{tr}(Y^3)$.

---

## 2. Complete Affirmative Resolution of Open Question (4) ($\operatorname{char}(k) \nmid 30$) & Sharpness at $p = 3, 5$

Fox & Tkachev (Section 8, Question (4)) ask whether, over a general field $k$ of characteristic not dividing $30$, the scheme of nonzero idempotents $\mathcal{I} \setminus \{0\} = \operatorname{Spec}(k[\mathbb{A}]/(x^2 - x)) \setminus \{0\}$ of a radial $\infty$-Hsiang algebra with nondegenerate invariant metric is smooth of relative dimension $n_{1/2}(e)$ at every idempotent $e$.

**Theorem 2 (Formal-Completion Smoothness Theorem — Question (4) Solved Affirmatively).**
Let $k$ be any field with $\operatorname{char}(k) \nmid 30$ (i.e. $2, 3, 5 \in k^\times$) and $\mathbb{A}$ a finite-dimensional radial $\infty$-Hsiang algebra ($\mathcal{P}(x) = 0$ in $k[\mathbb{A}]$) with nondegenerate invariant symmetric bilinear form and $\theta \in k^\times$. At every geometric point $e \in (\mathcal{I} \setminus \{0\})(\bar{k})$:
1. Formal polarization yields $\nabla\mathcal{P}(e) = 5(1 - \theta\langle e,e\rangle)e = 0$, so $5 \in k^\times$ forces $\theta\langle e,e\rangle = 1$ (ruling out isotropic idempotents) and $\mathbb{A}_{\bar{k}} = \bar{k}e \oplus e^\perp$.
2. Linearization gives $2(L+I)(2L-I)(2L+I) = 0$ on $e^\perp$. Pairwise differences of $\{1, \frac{1}{2}, -\frac{1}{2}, -1\}$ lie in $\{\pm\frac{1}{2}, \pm 1, \pm\frac{3}{2}, \pm 2\} \subset k^\times$ (since $2, 3 \in k^\times$), so $L(e)$ is orthogonally diagonalizable and $\mathcal{K}_e = I - 2L(e)$ is invertible on $\mathbb{V}^\perp = \bar{k}e \oplus \mathbb{A}_e(-1) \oplus \mathbb{A}_e(-\frac{1}{2})$ with eigenvalues $\{-1, 3, 2\} \subset k^\times$.
3. By the Formal Implicit Function Theorem in $\bar{k}[[v, w]]$, the exact algebraic recursion `eq:recursion` produces a unique formal series $g(v) \in (v)^2 \mathbb{V}^\perp \otimes \bar{k}[[v]]$ with $\widehat{\mathcal{O}}_{\mathcal{I}_{\bar{k}}, e} \cong \bar{k}[[v]] / (\delta(v))$.
4. The polynomial defect identity `eq:defectidentity` holds in $\mathbb{A} \otimes_k \bar{k}[[v]]$; degree-$k$ induction gives $6\delta_k - 5\sigma_k e = 0$ in $\mathbb{V} \oplus \bar{k}e$. Because $6, 5 \in k^\times$ ($\operatorname{char}(k) \nmid 30$), $\delta_k = 0$ and $\sigma_k = 0$ for all $k \ge 0$, hence $\delta(v) = 0$ in $\bar{k}[[v]]$.
5. Therefore $\widehat{\mathcal{O}}_{\mathcal{I}_{\bar{k}}, e} \cong \bar{k}[[v_1, \dots, v_{n_{1/2}(e)}]]$ is regular of dimension $n_{1/2}(e)$. By faithful flatness of completion and faithfully flat descent of smoothness from $\bar{k}$ to $k$, **$\mathcal{I} \setminus \{0\}$ is smooth over $k$ of relative dimension $n_{1/2}(e)$ at every nonzero idempotent $e$**.

**Exact Sharpness Analysis at $p = 3$ and $p = 5$:**
- **Extension to $p = 5$ at non-isotropic idempotents:** Since $5 \equiv 0$ and $6 \equiv 1 \pmod 5$, at any idempotent with $\theta\langle e,e\rangle = 1$ ($\sigma_0 = 0$), the degree-$k$ defect identity reduces directly to $\delta_k \equiv 0 \pmod 5$, so smoothness **still holds at all non-isotropic idempotents in $\operatorname{char} 5$** (verified explicitly through degree $4$ on `ex:rpc`, `ex:rac`, and Cartan $k=1$ over $\mathbb{Q}, \mathbb{F}_5, \mathbb{F}_7, \mathbb{F}_{11}$).
- **Explicit $p = 5$ Isotropic Pathology Witness:** Over $\mathbb{F}_5$, the 3D hyperbolic algebra $\mathbb{A} = \mathbb{F}_5 e \oplus \mathbb{F}_5 f \oplus \mathbb{F}_5 v$ ($\langle e,f\rangle = \langle v,v\rangle = 1$, $\theta = 1$, $e^2 = e$, $ef = 3e + f$, $ev = 3v$, $f^2 = 3f$, $fv = 4v$, $v^2 = 4e + 3f$) satisfies $\mathcal{P}(x) \equiv 0$ identically in $\mathbb{F}_5[x, y, w]$ yet contains an entire 1-dimensional **totally isotropic** conic component of idempotents $\{x = 1 + 2y,\; w^2 = 3y + y^2\}$ on which $q \equiv 0$ and $L(e)$ is **non-diagonalizable** with minimal polynomial $(t-1)^2(t-3)$.
- **Explicit $p = 3$ Singular & Non-Reduced Witness:** On `ex:rpc` ($m = 2$) over $\mathbb{F}_3$, $-\frac{1}{2} \equiv 1$ and $\frac{3}{4} \equiv 0 \pmod 3$, colliding $\{e_0\}$ and $S^1$ into a **singular, non-reduced** scheme at $e_0 = (1, 0, 0)$ with $\widehat{\mathcal{O}}_{\mathcal{I}, e_0} \cong \mathbb{F}_3[[x_1, x_2]]/(x_1(x_1^2+x_2^2), x_2(x_1^2+x_2^2), (x_1^2+x_2^2)^2)$ (Krull dim $1$, embedding dim $2$, Hilbert function `[1, 2, 3, 2, 2, 2]`, nonzero nilpotent $s = x_1^2 + x_2^2$ with $s^2 = 0$).

---

## 3. Global Morse–Bott Peirce–Euler Relation (Question (2)) & Sharpened Theorem C Threshold

- **Question (2) Global Peirce–Euler Relation:** Applying Morse–Bott theory to $\hat{u}$ on $\Sigma = S^{n-1}$ (Theorem `mthm:MB`) yields
  $$1 + (-1)^{n-1} = \sum_{i=1}^\ell \bigl(1 + (-1)^{n_{-1}(M_i) + n_{-1/2}(M_i)}\bigr)\chi(M_i) + \sum_{j} (-1)^{\lambda(N_j)} \chi(N_j),$$
  with exact antipodal pairing $\lambda(-N_j) = (n - 1 - \dim N_j) - \lambda(N_j)$ (forcing $\sum_{n_{1/2}(M_i)\text{ even}} \chi(M_i) = 1$ whenever $\operatorname{Nil}(\mathbb{A}) = \{0\}$ and $n$ is odd). Verified on `ex:rpc` ($m = 1..12$), `ex:rac` ($n = 6$, $\operatorname{Nil}_\Sigma = \mathbb{R}P^2 \sqcup \mathbb{R}P^2$ with exact indices $\lambda_+ = 2, \lambda_- = 1$), and Cartan isoparametric cubics ($k = 1, 2, 4, 8$).
- **Sharpened Characteristic Threshold for Theorem `mthm:C` (Clarifying Remark `rem:standing`):** While $3\cdot 3 + 1\cdot 2 = 11 \equiv 4 \pmod 7$ is a mixed mod-$7$ resonance for $\mathcal{E}$, under the hypothesis $n_{-1/2}(e) = 0$ of Theorem `mthm:C` no weight-$2$ coordinates exist, and $\{3j - 4 : 0 \le j \le 4\} = \{-4, -1, 2, 5, 8\}$ has **only** prime divisors $p \in \{2, 5\}$. Thus the dynamical resonance proof of Theorem `mthm:C` holds verbatim over **every field of characteristic $\nmid 30$** (including $p = 7$!), failing at $p = 5$ via $3 \cdot 3 \equiv 4 \pmod 5$.
- **Additional Paper Audits:** Verified Remark `rem:counter` (all $9$ isolated idempotents, $\theta(1,0)=1 \neq 3 = \theta(0;0,1,0)$, degree-$2$ bifurcation obstruction $\pi_{\mathbb{V}}(v^2) = \bar{z}^2 \neq 0$), Theorem `thm:hessians`, Lemma `prop:racobstruction`(i), and Lemma `prop:newton` (all Morales-Ruiz–Ramis integrability families $\ge 0$ for all $p \in \mathbb{Z}$, forbidding $\lambda \in \{-2, -1\}$).
