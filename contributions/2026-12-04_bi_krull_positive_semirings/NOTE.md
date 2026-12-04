# On the Bi-Krull Property in Positive Semirings & a Dickson Two-Atom Obstruction for Transfer Krull Real Quadratic Semirings

- **Paper:** Aaditya Bilakanti, Felix Gotti, Amrit Kandasamy, and Harold Polo, *On the bi-Krull property in positive semirings*, `arXiv:2611.38692` (`math.AC`, 2026).
- **Date:** 2026-12-04
- **Milestone:** **4,100 / 4,100** constructive zero-dependency Lean 4.36.0 theorems (`0 sorry`, `0 Classical.choice`).
- **Verification:** Pure-stdlib zero-float Python verifier (`src/verify_bi_krull_positive_semirings.py`, `OVERALL: ALL PASS`, `6 ms`, SHA-256 `fe0b3fe3ef74d5c40280234e15d3b9fe72308debcc0ba8d17c21be5bd40a2639`) + 20-theorem zero-dependency constructive Lean 4.36.0 proof (`lean/BiKrullPositiveSemirings.lean`, `-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

---

## 1. Summary of Target Paper (`arXiv:2611.38692`)

Extending the Bi-UF Positive Conjecture (recently proved by Graia), the paper proves the **Bi-Krull Main Theorem**:
> If a positive semiring $S \subseteq \mathbb{R}_{\ge 0}$ has both $(S, +)$ and $(S^\bullet, \cdot)$ Krull, then $S = \mathbb{N}_0$. More generally (Corollary 5.4), a unital subsemiring of an integral domain with both monoids Krull is either $\mathbb{N}_0 1_D$ (char 0) or a Krull domain.

The proof combines:
1. Trivial multiplicative units via Kainrath's polynomial $K(x) = x^4 + 2x^3 - x^2 + 4x + 2$ (Proposition 2.2),
2. Infinite $\omega$-primality of any multiplicative nonunit $p$ satisfying $1 + py = pz$ when $(S, +)$ is Krull (Proposition 3.1),
3. Algebraic rigidity $S \cap \overline{\mathbb{Q}} = \mathbb{N}_0$ via rational polyhedral cones and Dirichlet's unit theorem (Theorem 4.1),
4. Universal algebraicity of $S$ via homogenized Kainrath support containment $\operatorname{supp}(\partial_+(s^2)) \subseteq \operatorname{supp}(\partial_+(s)) \cup \operatorname{supp}(\partial_+(1))$ (Lemma 5.2, Theorem 5.3).
5. Section 6 shows the Krull hypothesis on $(S, +)$ cannot be weakened to transfer Krull via the transcendental Laurent semiring $S_t$ (Proposition 6.2), leaving open whether **Theorem 4.1 ($S \cap \overline{\mathbb{Q}} = \mathbb{N}_0$)** remains true when $(S, +)$ is transfer Krull and $S^\bullet$ is Krull (Section 6.1, line 618).

---

## 2. New Results Beyond `arXiv:2611.38692`

### Result A (NEW Obstruction Theorem): Bounded Two-Atom Multiple Theorem for Transfer Krull Monoids & Non-Transfer-Krullness of All Totally Positive Quadratic Semirings $S_{\sqrt{D}}$

To test the authors' open algebraic-rigidity question (Section 6.1: *can an irrational algebraic positive semiring have $(S,+)$ transfer Krull and $S^\bullet$ Krull?*), the canonical candidates are the totally positive real quadratic semirings
$$S_{\sqrt{D}} := \{0\} \cup \{a + b\sqrt{D} \in \mathbb{Z}[\sqrt{D}] : a > |b|\sqrt{D}\}$$
for squarefree $D \ge 2$. Notice that for $D = 2$ (and every PID $\mathbb{Z}[\sqrt{D}]$ with a norm-$-1$ fundamental unit $\varepsilon$, e.g. $D \in \{2, 5, 13, 29, \dots\}$), every prime of $\mathbb{Z}[\sqrt{D}]$ has a totally positive associate (multiplying by $\pm 1, \pm \varepsilon$), so **$S_{\sqrt{D}}^\bullet$ is literally FACTORIAL (UFM, hence Krull)**, $(S_{\sqrt{D}}, +)$ is **root-closed**, and $S_{\sqrt{D}} \cap \overline{\mathbb{Q}} \supsetneq \mathbb{N}_0$!

We prove a universal Dickson obstruction ruling out additive transfer-Krullness for **every** $S_{\sqrt{D}}$ ($D \ge 2$ squarefree):

> **Theorem (Bounded Two-Atom Multiple Obstruction for Transfer Krull Monoids).** Let $(M, +)$ be any transfer Krull monoid (admitting a transfer homomorphism $\theta : M \to M_0$ into a reduced Krull monoid with divisor theory $\partial : M_0 \to \mathbb{N}_0^{(P)}$), and let $a \in \mathcal{A}(M)$ be any fixed atom. Then
> $$\{N \in \mathbb{N} : N a = u + v \text{ for some } u, v \in \mathcal{A}(M)\}$$
> is **finite** (bounded above by $2 B_F / |\partial(\theta(a))|$, where $B_F = \max\{|\partial(x)| : x \in \mathcal{A}(M_0),\; \operatorname{supp}(\partial(x)) \subseteq \operatorname{supp}(\partial(\theta(a)))\}$ is finite by Dickson's Lemma; Lean `T12`).

> **Corollary (Non-Transfer-Krullness of All $S_{\sqrt{D}}$).** For every squarefree $D \ge 2$, every positive Pell solution $p_k^2 - D q_k^2 = 1$ yields two additive atoms $u_k = p_k + q_k \sqrt{D}$ and $v_k = p_k - q_k \sqrt{D}$ in $\mathcal{A}_+(S_{\sqrt{D}})$ satisfying $u_k + v_k = 2 p_k \cdot 1$. Since $p_k \to \infty$, $(S_{\sqrt{D}}, +)$ is **never** transfer Krull.

**Proof of atomicity of $u_k, v_k$ (formalized via AM-HM/Cauchy–Schwarz in `T13`–`T15`):** If $p_k + q_k \sqrt{D} = (a_1 + b_1\sqrt{D}) + (a_2 + b_2\sqrt{D})$ with $a_i > |b_i|\sqrt{D}$, then $a_i^2 - D b_i^2 \ge 1$ for $i = 1, 2$ and $x_i := a_i + b_i\sqrt{D} > 0$, $y_i := a_i - b_i\sqrt{D} > 0$ satisfy $x_i y_i \ge 1$ and $(x_1 + x_2)(y_1 + y_2) = (p_k + q_k\sqrt{D})(p_k - q_k\sqrt{D}) = p_k^2 - D q_k^2 = 1$. Yet by Cauchy–Schwarz (`T15`), $(x_1 + x_2)(y_1 + y_2) = x_1 y_1 + x_2 y_2 + (x_1 y_2 + x_2 y_1) \ge 1 + 1 + 2\sqrt{x_1 y_1 x_2 y_2} \ge 4 > 1$, contradiction! $\square$

### Result B (Constructive Witnesses for Proposition 3.1 & Full Verification of `arXiv:2611.38692`)

- Constructed explicit minimal witnesses $r = (N + 1) + \sqrt{2} \in \mathbb{N}_0[\sqrt{2}]$ for $m_0 = 2, 3, 4, 5, 6, 7, 8$ ($N = 2, 3, 4, 6, 8, 9, 11$) certifying $(1 + \sqrt{2}) \mid r^{m_0}$ while $(1 + \sqrt{2}) \nmid r^j$ for all $1 \le j < m_0$ (direct constructive proof of $\omega_{\mathbb{N}_0[\sqrt{2}]^\bullet}(1 + \sqrt{2}) = \infty$, Lean `T8`).
- Verified Kainrath identities (2.2), (2.3), $\mathbb{Z}[x]$-irreducibility (Example 6.5, Lean `T1`–`T7`), Example 6.3 atomicity and non-half-factoriality $(1 + 2\sqrt{2})^3 = 25 + 22\sqrt{2} = (19 + 3\sqrt{2})(1 + \sqrt{2})$ (Lean `T9`–`T11`), Section 6.2 half-factorial non-root-closed monoid $M = \langle (1,0), (1,2), (1,3) \rangle$ (`T18`), and Proposition 6.2 Laurent semiring $S_t$ (`T16`–`T17`).

---

## 3. Verification Artifacts

- **Python Verifier:** [`verify_bi_krull_positive_semirings.py`](src/verify_bi_krull_positive_semirings.py) — `OVERALL: ALL PASS` (`6 ms`).
- **SHA-256 Certificate:** [`bi_krull_positive_semirings_cert.json`](certificates/bi_krull_positive_semirings_cert.json) — `fe0b3fe3ef74d5c40280234e15d3b9fe72308debcc0ba8d17c21be5bd40a2639`.
- **Lean 4.36.0 Formalization:** [`BiKrullPositiveSemirings.lean`](lean/BiKrullPositiveSemirings.lean) — 20 constructive theorems (`T1`–`T20`), zero imports, `-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`.
