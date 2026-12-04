# Audit & Verification Note — arXiv:2612.06146

**Title:** Characterization of uniqueness, stability, and reducibility for stiffness tensors in 2D  
**Authors:** Antonio Cocan, Maarten V. de Hoop, Joonas Ilmavirta, Matti Lassas, and Anthony Várilly-Alvarado  
**arXiv ID:** `arXiv:2612.06146` (`math.AG` / `math.AP`)  
**Repository Registration:** MSI `frontier-knowledge-hub-msi2` — Cycle #318 (Sweep `#4692`, Contrib `#4590`)  
**Overlap Check (`OV=0`):** Verified zero prior entries across `radar/`, `contributions/`, `dispatch/`, and `ledger/`.

---

## 1. Executive Audit Summary

**Overall Verdict:** **VERIFIED WITH 4 EXPLICIT SYMBOLIC FINDINGS & REPAIRS** — independent symbolic verification over $\mathbb{Q}[a_{11},a_{12},a_{13},a_{22},a_{23},a_{33}]$ confirms all main theorems (`Theorems 1.2–1.6`) and qualitative examples, while uncovering four concrete algebraic/editorial defects in auxiliary formulas and numerical evaluations (all cleanly repairable):

1. **Finding F1 (`eq:conditions_to_be_slowness_polynomial`, lines 388–394 — Component-Index Permuted Labeling):**
   - `eq:slPol` (line 377) orders $(c_1,\dots,c_8)$ as $(x^4, x^3y, x^2y^2, xy^3, y^4, x^2, xy, y^2)$, whereas `eq:conditions_to_be_slowness_polynomial` assigns $c_4 = -(a_{11}+a_{33})$ (actually coeff of $x^2$), $c_5 = 2(a_{13}a_{22}-a_{12}a_{23})$ ($xy^3$), $c_6 = -2(a_{13}+a_{23})$ ($xy$), and $c_7 = a_{22}a_{33}-a_{23}^2$ ($y^4$).
2. **Finding F2 (Line 474 — False Global Ideal Equality $\langle g_1, g_2, g_3\rangle = \langle p_1, p_2, p_3\rangle$):**
   - Line 474 claims $(g_1, g_2, g_3)$ and $(p_1, p_2, p_3)$ generate the *same ideal* in $\R[a_{11},\dots,a_{33}]$.
   - **Refutation:** Take $\ba = (1, -1, 0, 1, 0, 2) \in \V(h_1, h_2, h_3) \setminus E^+(2)$. At this point $p_1(\ba) = p_2(\ba) = p_3(\ba) = 0$ identically, whereas $g_1(\ba) = g_3(\ba) = -1 \neq 0$. Thus $\langle p_1, p_2, p_3\rangle \subseteq \langle g_1, g_2, g_3\rangle \cap \langle h_1, h_2, h_3\rangle \subsetneq \langle g_1, g_2, g_3\rangle$. Notice Theorem `1.6(2)` itself remains valid on $E^+(2)$ since $\V(h_1, h_2, h_3) \cap E^+(2) = \emptyset$.
3. **Finding F3 (Lines 509–512 — False $6\times 6$ Minor Identification $m_i := p_i\det(\ba)$ for $i=1,2$):**
   - Lines 509–512 state that *"Three of these $6\times 6$ minors are $m_i := p_i\det(\ba)$ for $i=1,2,3$."*
   - **Refutation & Exact Repair:** The first 5 rows of $\phi(\ba)$ are quadratic (linear Jacobian rows) and the last 3 rows are linear (constant Jacobian rows), so **every one of the $\binom{8}{6}=28$ $6\times 6$ minors of $J(\ba)$ has total degree at most $5$**. Because $\deg(p_1\det\ba) = 3 + 3 = 6$, $p_1\det(\ba)$ cannot equal any single minor of $J(\ba)$.
   - Exact $\Z[\ba]$ determinant expansion yields the true degree-5 minors (selecting rows $(0,1,2,3,4,r)$ for $r \in \{5,6,7\}$):
     $$M_{(0,1,2,3,4,5)} = 8\,g_1(\ba)\det(\ba),\qquad M_{(0,1,2,3,4,6)} = 16\,g_2(\ba)\det(\ba) = 16\,p_3\det(\ba),\qquad M_{(0,1,2,3,4,7)} = 8\,g_3(\ba)\det(\ba),$$
     while $p_2\det(\ba) = \frac{1}{8}(M_{(0,1,2,3,4,5)} - M_{(0,1,2,3,4,7)})$ is a difference of two minors and $p_1\det(\ba)$ lies in $\langle M_{(0,1,2,3,4,5)}, M_{(0,1,2,3,4,6)}, M_{(0,1,2,3,4,7)}\rangle$ with linear cofactors. (Plus minor typo `\V(h_1, h_2, h_2)` on line 865 instead of `\V(h_1, h_2, h_3)`.)
4. **Finding F4 (Section 1.2, Lines 527–547 — Mismatched Concrete Example Tensor vs Slowness Polynomial & $\rect$):**
   - For the explicitly displayed matrix $\ba = \begin{pmatrix} 2 & 1 & 1 \\ 1 & 4 & 1 \\ 1 & 1 & 2 \end{pmatrix}$, exact evaluation yields $\det(\ba) = 10 > 0$, **$\rect(\ba) = 8 \neq 3$**, and **$P_\ba(x,y) = 3x^4 + 2x^3y + 5x^2y^2 + 6xy^3 + 7y^4 - 4x^2 - 4xy - 6y^2 + 1$**, differing from the stated $\rect(\ba)=3$ and $5x^4 + 4x^3y + 7x^2y^2 + 4xy^3 + 7y^4 - 5x^2 - 4xy - 6y^2 + 1$ (note $-(a_{11}+a_{33}) = -5$ already conflicts with $a_{11}=a_{33}=2$; setting $a_{11}=3$ yields $\rect=3$ but $c_3=9, c_4=6$). The tensor remains genuinely positive-definite and oblique ($\rect=8 \neq 0$).

Everything else checks out cleanly: polar $\SO(2)$ identity $\rect(\ba) = -4\Im(\bar z_2^2 z_4)$ (`Theorem 1.2`), cofactor membership $\rect \in \langle g_1, g_2, g_3 \rangle$ (`Theorem 1.6`), kernel $\mathbf{e} = (1,1,0)$ on $\V(H)$ (`8 T_1 = \mathbf{e}^\top \ba \mathbf{e}`), and all Appendix A concrete counterexamples.

---

## 2. Exact Computational & Formal Verification

1. **Zero-Float Exact Python Verifier (`src/verify_elastic_stiffness_2d.py`):**
   - Pure stdlib `int` & `fractions.Fraction` over sparse multivariate $\mathbb{Q}[a_{11},a_{12},a_{13},a_{22},a_{23},a_{33}]$.
   - Verifies $\rect(\ba) = -4\Im(\bar z_2^2 z_4)$ term-by-term and $\SO(2)(\mathbb{Q})$ invariance under exact $3\text{-}4\text{-}5$ rotation.
   - Symbolically computes all 28 $6\times 6$ minors of $J(\ba)$, proves degree $\le 5$ everywhere, verifies exact identities $M_{(0..4,5)} = 8 g_1 \det\ba$, $M_{(0..4,6)} = 16 g_2 \det\ba$, $M_{(0..4,7)} = 8 g_3 \det\ba$, refutes $m_1=p_1\det\ba$ and ideal equality at $\ba = (1,-1,0,1,0,2)$, and solves linear cofactors for $\rect(\ba), p_1 \in \langle g_1, g_2, g_3 \rangle$.
   - Emits `certificates/elastic_stiffness_2d_cert.json` (`OVERALL: ALL PASS`, SHA-256 checksum).

2. **Lean 4.36.0 Formalization (`lean/ElasticStiffness2D.lean`):**
   - Zero-dependency, 20 theorems (`T1`–`T20`) compiled with `lean -DwarningAsError=true`.
   - `0 sorry`, `0 warnings`, and **`0 Classical.choice`** verified via `#print axioms` across all 20 theorems.
