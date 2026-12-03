# Griffiths Non-Vanishing in Families of Triple Products of Curves (`arXiv:2612.00332`)

- **Paper:** Ari Shnidman & Naomi Sweeting, *Griffiths non-vanishing in families of triple products of curves* (`arXiv:2612.00332`, `math.AG` / `math.NT`, Dec 2026) — companion paper to `arXiv:2612.00336` (verified in Contrib #1472).
- **Verification Status:** **ALL PASS** — Pure-stdlib zero-float exact rational verifier (`217 ms`, SHA-256 `7d6c9cbbb4ed5b04702a106d1684306f0a957f5c0d51b5648c771f9c0505c13d`) + **20 / 20** zero-dependency constructive Lean 4.36.0 theorems (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, **`0 Classical.choice`**).

---

## Key New Results, Sharpenings, and Manuscript Errata

### 1. NEW Exact Closed-Form Theorem for $K_4(t, s, s, s)$ (`Lemma 3.1` Made Quantitative & Constructive)
For the complete graph $K_4$ with edge lengths $\mu(0j) = t$ ($j = 1, 2, 3$) and $\mu(ij) = s$ ($1 \le i < j \le 3$), we discover and prove symbolically over $\mathbb{Z}[t, s]$ (Lean theorems `T1`–`T11`):
$$(\wedge^{2,1} N(t, s, s, s)) \cdot v(t, s) = (3t + s)^2 \cdot t \cdot \mathrm{Cer}_0,$$
where $v(t, s) = (-A,\, A,\, B,\, -A,\, -B,\, -A,\, B,\, A,\, -A)$ with $A = t(2t + s)$ and $B = t^2$. Because $\gcd(t, s) = 1 \implies \gcd(t^2, (3t + s)^2) = 1$ (`T10`–`T11`), no cancellation occurs in the $B / (3t + s)^2$ coordinates, yielding the **exact quadratic torsion law**:
$$o_2\bigl(K_4(t, s, s, s)\bigr) = \left(\frac{3t + s}{\gcd(t, s)}\right)^2, \qquad o_1\bigl(\Delta_0(K_4(t, s, s, s))\bigr) = 2\left(\frac{3t + s}{\gcd(t, s)}\right)^2.$$
- This provides an **explicit, constructive proof of Lemma 3.1 for $d = 4$** without invoking $\mathbb{Z}_p$-compactness (`Lemma 3.3`), verified across all $64$ pairs $(t, s) \in \{1,\dots,8\}^2$ plus $18$ non-uniform $(t, s_{12}, s_{13}, s_{23})$ tuples (reaching $o_2 = 3384$).
- Setting $t = s = 1$ immediately recovers `Prop. 4.5`: $o_2 = (3 + 1)^2 = 16$ and $v(1, 1) = (-3, 3, 1, -3, -1, -3, 1, 3, -3)$.

### 2. Strict Sharpening of `Prop. 4.5`, `Lemma 4.6`, and `Corollary 4.7` (`8 -> 16`)
We verify the exact $9 \times 9$ matrix $\wedge^{2,1} N$ (`lines 602–612`) matches `Def. 1.1` identically, has determinant $-8192$ and exact Smith Normal Form $(1, 1, 1, 1, 4, 4, 4, 4, 32)$, confirming $J^2(K_4) \cong (\mathbb{Z}/4)^4 \times \mathbb{Z}/32$, $\mathrm{ord}(\mathrm{Cer}_0) = 16$, and $\mathrm{ord}(2\,\mathrm{Cer}_0) = 8$. Combining Remark 1.3(1)(b) (`line 275`) with our **Universal Exact Doubling Law** $o_1(\Delta_0) = 2\,o_2(\mathrm{Cer}_0)$ (established for `arXiv:2612.00336` in Contrib #1472):
- $o_1(\Delta_0(K_4)) = 32$, so $2\,\Delta_0$ (corresponding to $Z_t = \Delta_{P_1} + \Delta_{P_2}$ with both $P_1, P_2$ reducing to vertex $0$) has exact order **$16$** (`T12`).
- Hence **`Prop. 4.5` strictly sharpens from `8` to `16`**, and **`Lemma 4.6` / `Corollary 4.7` strictly relax from $\lambda \notin 1 + 8\mathbb{Z}_2$ to $\lambda \notin 1 + 16\mathbb{Z}_2$**.

### 3. Repair of Two Proof Bugs in `Lemma 3.1` (`lines 401–405`) via a 1-Line Linear Functional & Universal Syzygy
We identify two genuine bugs in the proof of Eq. (3.3)–(3.4) (`lines 401–405`):
1. **Sign error (`line 404`):** Since $b_{01} = b_{12} + b_{13} + \dots$ and $b_{03} = -b_{13} - b_{23} + \dots$, one has $b_{01} - b_{03} = b_{12} + 2 b_{13} + b_{23} + \dots$, so $(b_{01} - b_{03}) \wedge b_{13} = b_{12} \wedge b_{13} - b_{13} \wedge b_{23} + \dots$ (**minus**, not $+ b_{13} \wedge b_{23}$). With the manuscript's erroneous `+` sign, for $d = 4$ one would actually have $v_{13}^{\text{typo}} - v_{12} - v_{23} = (2, 0, 0) = 2\,b_{12} \wedge b_{13} \in \mathrm{Span}_\mathbb{Q}$ (`T14`)!
2. **Invalid dropping & projection (`lines 402–403`):** Dropping generators $(b_{0i} - b_{0j}) \wedge b_{ij}$ with $i > 1$ is not equivalent a priori (since $v_{23}$ couples $C_2$ and $C_3$), and projecting to $\{b_{1i} \wedge b_{1j} \mid i < j < 4\}$ gives a 1-dimensional space ($\mathrm{Span}\{b_{12} \wedge b_{13}\}$), whereas line 404 retains $b_{12} \wedge b_{23} \in C_2$ and $b_{13} \wedge b_{23} \in C_3$.

**Complete 1-line replacement proof for ALL $d \ge 4$ (`T13`):** Define $\Phi : \wedge^2 H^1(K_d, \mathbb{Q}) \to \mathbb{Q}$ by $\Phi(b_{12} \wedge b_{13}) = \Phi(b_{12} \wedge b_{23}) = \Phi(b_{13} \wedge b_{23}) = 1$ and $\Phi = 0$ on all other basis vectors. Then $\Phi((b_{0i} - b_{0j}) \wedge b_{ij}) = 0$ for EVERY $0 < i < j < d$ (trivially if $\{i,j\} \not\subset \{1,2,3\}$, and $-1+1=0$, $+1-1=0$, $-1+1=0$ on the 3 pairs in $\{1,2,3\}$), whereas $\Phi(b_{12} \wedge (b_{01} + b_{02})) = 2 \neq 0$ and $\Phi(b_{12} \wedge b_{01}) = 1 \neq 0$. Moreover, the generators obey the **universal syzygy** $\sum_{0 < i < j < d} (b_{0i} - b_{0j}) \wedge b_{ij} = \sum_{i=1}^{d-1} b_{0i} \wedge b_{0i} = 0$, and span a subspace of exact rank $\binom{d-1}{2} - 1$ (verified for $d = 4, 5, 6, 7$).

### 4. Exact $S_4$ Plethysm (No Magma Needed), $S_4$-Quartic Identities, & Additional Manuscript Errata
- **`Lemmas 4.2 & 4.3` (`T15`):** Exact $S_4$ character table proves $W = \mathrm{std} \otimes \mathrm{sgn}$ has $\chi_W = (3, -1, -1, 0, 1)$, $\chi_{\wedge^3 W} = (1, 1, 1, 1, 1)$ ($\dim(\wedge^3 W)^{S_4} = 1$), and $\chi_{\mathbb{S}_{(2,1)} W} = (8, 0, 0, -1, 0) = \chi_2 + \chi_{\mathrm{std}} + \chi_W$ ($\dim(\mathbb{S}_{(2,1)} W)^{S_4} = 0$), with $20 = 4 \cdot 1 + 2 \cdot 8$.
- **`Sec. 4 & 5.2` (`T16`–`T18`):** Exact polynomial identities $C_t(x, y, -x-y) = t(x^2 + xy + y^2)^2$ (proving $C_t \cap \{x+y+z=0\} = 2(P_1 + P_2)$ for all $t \neq 0$), $C_0 = (x+y+z)(x+y-z)(x-y-z)(x-y+z)$, and the $\mathbb{Q}(u)$-isomorphism $E_t \cong E_u$ at $t = 1 - u$ via $x = (u+3)X$, $y = (u+3)^2 Y$ with matching degree-6 Legendre $j$-invariant $256(u^2 - u + 1)^3 / (u^2(u-1)^2)$.
- **`Prop. 3.5` & `Lemmas 2.1, 2.4, 3.3` (`T19`–`T20`):** Exact local node-depth factorization, $K_5$ node-depth verification, $(x^p - x)/p$ counterexample, and cycle-descent ring identities.
- **Additional Manuscript Typos Catalogued:**
  1. `Def. 1.1` (`line 239`): domain written $H_1(\Gamma) \otimes H^1(\Gamma)$, missing $\wedge^2$ (should be $\wedge^2 H_1(\Gamma) \otimes H^1(\Gamma)$).
  2. `Lemma 3.1` (`line 362`): ambient dimension written $\mathbb{Z}^{1 + (d-1)(d-2)}$, missing `/2` (should be $\mathbb{Z}^{1 + \binom{d-1}{2}}$).
  3. `Lemma 3.1` (`lines 366, 370`) & `Prop. 3.5` (`line 470`): mixes $0$-based vertices $\{0,\dots,d-1\}$ with $1$-based formulas `b_{1j}, b_{1i}`, `1j for 1 < j <= d`, `j - 1 |-> t b_{1j}`, and `i > 1` (should be `b_{0j}, b_{0i}`, `0j for 0 < j < d`, `j - 0 |-> t b_{0j}`, and `i >= 1` / `i > 0`).
  4. Proof of `Thm. A` (`line 504`): writes `H^2_\et((C_u^3)_{\overline K}, \Q_\ell/\Z_\ell(2))` instead of `H^3_\et`.

---

## Artifacts
- Verifier: [`src/verify_griffiths_nonvanishing_triple_products.py`](src/verify_griffiths_nonvanishing_triple_products.py)
- Certificate: [`certificates/griffiths_nonvanishing_triple_products_cert.json`](certificates/griffiths_nonvanishing_triple_products_cert.json)
- Lean 4.36.0 proof: [`lean/GriffithsTripleProducts.lean`](lean/GriffithsTripleProducts.lean)
