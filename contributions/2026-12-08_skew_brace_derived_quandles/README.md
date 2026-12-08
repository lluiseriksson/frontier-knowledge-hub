# 2612.08654 — On Quandles Obtained from Skew Braces

- **Paper:** Mirei Itabashi, *On quandles obtained from skew braces*, `arXiv:2612.08654`
- **Core Results Formalized & Verified:**
  1. **Theorem B (`thm:cyclic-Alexander`) & $z$-Deformation Quandles**: For any skew brace $(X, +, \circ)$ and $u$-distributive $z \in X$, $a *_z b = \varphi_z(a) + b - \varphi_z(b)$ ($\varphi_z(a) = -z + a \circ z$) defines a quandle; over cyclic additive groups $C_n$, $(C_n, *_z) \cong \Lambda_n/(t - m_z) = Q(n, m_z)$ with $m_z = -z + 1 \circ z$.
  2. **Theorem C (`quest:l_classification`)**: $Q(n, m)$ ($m \in (\mathbb{Z}/n\mathbb{Z})^\times$) is realized over $(C_n, +, \circ)$ iff there exist $z \in C_n$ and $\ell : C_n \to (\mathbb{Z}/n\mathbb{Z})^\times$ solving $\ell(a + \ell(a)b) \equiv \ell(a)\ell(b) \pmod n$ and $(\ell(a)-1)z \equiv (m-1)a \pmod n$.
  3. **Standard Construction & Rump Multiplicative Group Dichotomy (`ex:affine_l`, `prop:multgroup`)**: $\ell(a) = 1 + ca$ lands in $(\mathbb{Z}/n\mathbb{Z})^\times$ iff $\operatorname{rad}(n) \mid c$; for $z=1$ ($c = m-1$), $(C_n, \circ) \cong C_{n/2} \times C_2$ iff $4 \mid n$ and $m \equiv 3 \pmod 4$, and $\cong C_n$ otherwise. Also checks stabilizer subgroups $K_z$ for non-generators $z$ and benchmark examples `skb(4,2)`, `skb(8,5)`, and $n=12, m=7$.
- **Verification (`ovh-compute`):**
  - `python3 -W error verify_skew_brace_derived_quandles.py` -> exact brute-force enumeration of $\ell$-equations, left brace axioms, quandle axioms, radical divisibility, and exact multiplicative group element orders (`OVERALL: ALL PASS`).
  - `lean lean/SkewBraceDerivedQuandles.lean` -> 20 `Init`-only Lean 4.36.0 theorems, `-DwarningAsError=true`, `AXIOMS_VERIFIED=ALL_ZERO_BAD`.
