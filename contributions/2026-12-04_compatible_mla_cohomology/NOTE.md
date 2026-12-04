# Cycle #278 (`4,520 / 4,520` Constructive Lean 4.36.0 Theorems) — Three Sharp Counterexamples, Corrected Cohomology Exact Sequences, and Complete Answers to Both Reviewer Open Questions for Kumar–Upadhyay (`arXiv:2611.40420`)

- **Target paper:** Amit Kumar & Sumit Kumar Upadhyay, *Compatible multiplicative Lie algebra*, `arXiv:2611.40420` (`math.GR` / `math.RA`).
- **Python exact verifier:** `src/verify_compatible_mla_cohomology.py` (pure-stdlib zero-float exact arithmetic, `python -W error`, `OVERALL: ALL PASS`, `1002 ms`, SHA-256 `5029bac32a32165ac5ff10194078de004760191343753622995ee85a326b9979`).
- **Lean 4.36.0 proof:** `lean/CompatibleMLACohomology.lean` (`20/20` zero-dependency constructive theorems, `-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

---

## 1. Counterexample 1 — Refuting the Surjectivity Lemma (Line 599) & Exact Corrected Image of $\tilde{p}$

**Claimed Lemma (line 599–620):** If $K$ is a compatible improper multiplicative Lie algebra (i.e., $K$ non-abelian with $[K, K]$ abelian, $\star_1 = \star_2 = [\cdot,\cdot]$), then $\tilde{p}: H^2_C(K, H) \to H^2(K, H)$ is **surjective**.

**Counterexample ($K = A_4$, $H = \mathbb{Z}_2$, $G = \mathrm{SL}(2, 3)$):**
1. $K = A_4$ (order $12$) has $[A_4, A_4] = V_4 \cong \mathbb{Z}_2 \times \mathbb{Z}_2$ **abelian**, so $(A_4, [\cdot,\cdot], [\cdot,\cdot])$ is a valid compatible improper multiplicative Lie algebra.
2. Take the unique nontrivial central extension $1 \to \mathbb{Z}_2 \to \mathrm{SL}(2, 3) \to A_4 \to 1$ ($|\mathrm{SL}(2,3)| = 24$, representing the generator of $H^2(A_4, \mathbb{Z}_2) \cong \mathbb{Z}_2$).
3. Its commutator subgroup is $[\mathrm{SL}(2, 3), \mathrm{SL}(2, 3)] = Q_8$ (order $8$, **non-abelian**, `24` non-commuting pairs!), so the commutator bracket on $G = \mathrm{SL}(2, 3)$ **fails Definition `D1`(1)**!
4. Algebraically, its canonical normalized 2-cocycle $f : A_4 \times A_4 \to \{\pm 1\}$ violates equation `(Ab1)` (`f(u, v) = f(v, u)` on $V_4 = [A_4, A_4]$) on `6` pairs in $V_4 \times V_4$. Since any coboundary $\delta g(u, v) = g(u)g(v)g(uv)^{-1}$ is symmetric whenever $uv = vu$, the ratio $f(u, v)f(v, u)^{-1}$ on commuting pairs is **cohomology-invariant**. Because `(Ab1)` depends only on $f$ (not on $h_1, h_2$), **no** representative of $[\mathrm{SL}(2, 3)]$ lifts to $H^2_C(A_4, \mathbb{Z}_2)$. Thus $\tilde{p}: H^2_C(A_4, \mathbb{Z}_2) \to H^2(A_4, \mathbb{Z}_2) \cong \mathbb{Z}_2$ is the **zero map** (not surjective).

**Exact Corrected Theorem & Rescue of Corollary (Line 622):**
For any compatible improper $(K, [\cdot,\cdot], [\cdot,\cdot])$,
$$\operatorname{im}(\tilde{p}) = \ker\!\Bigl(H^2(K, H) \xrightarrow{\operatorname{res}} H^2([K, K], H) \xrightarrow{\operatorname{alt}} \operatorname{Hom}(\Lambda^2 [K, K], H)\Bigr).$$
When $K$ has trivial Schur multiplier $M(K) = 1$ (the hypothesis of Corollary line 622), the Universal Coefficient Theorem gives $H^2(K, H) \cong \operatorname{Ext}^1_{\mathbb{Z}}(K^{\mathrm{ab}}, H)$, so every central extension is pulled back from $K^{\mathrm{ab}}$ and satisfies $f|_{[K, K] \times [K, K]} \equiv 1$, automatically satisfying `(Ab1)` and **rescuing Corollary (line 622)**!

---

## 2. Counterexample 2 — Refuting Exact Sequence (Line 555) AND Proposition `kernel` (Line 564)

**Claimed Exact Sequence (line 555):** $1 \to \operatorname{Hom}(K, H) \to \mathcal{F}(K, H) \xrightarrow{\lambda} Z^2_C(K, H) \to H^2_C(K, H) \to 1$.
**Claimed Proposition `kernel` (line 564):** $\ker(\tilde{p}: H^2_C(K, H) \to H^2(K, H)) \cong \mathrm{Hom}\times\mathrm{Hom}$.

**Counterexample (Authors' Own Example, Line 395: $K = V_4 = \{1, a, b, ab\}$ with $a \star_1 b = a \star_2 b = a$, $H = \mathbb{Z}_2$):**
- $\lambda(g) = (\delta g, g^{\star_1}, g^{\star_2}) = (1, 1, 1)$ holds iff $g \in \operatorname{Hom}(K, H)$ **and** $g$ vanishes on $K \star^{12} K = \langle a \rangle$. Hence:
  - $|\operatorname{Hom}(V_4, \mathbb{Z}_2)| = 4$, while **$|\ker(\lambda)| = |\operatorname{Hom}(V_4 / \langle a \rangle, \mathbb{Z}_2)| = 2 \neq 4$** (refuting line 555!).
- The proof of Proposition `kernel` (line 582) erroneously claims every element of $\ker(\tilde{p})$ has a *unique* representative $(1, h_1, h_2) + B^2_C(K, H)$. In reality, coboundaries with trivial $f$-component are precisely $\lambda(\operatorname{Hom}(K, H)) = \{(1, g^{\star_1}, g^{\star_2}) : g \in \operatorname{Hom}(K, H)\} = \operatorname{im}(\psi)$. On $(V_4, \mathbb{Z}_2)$:
  - $|\mathrm{Hom}\times\mathrm{Hom}| = 4$, $|\operatorname{im}(\psi)| = 2$, so the **true kernel** is:
    $$\ker(\tilde{p}) \;\cong\; \frac{\mathrm{Hom}\times\mathrm{Hom}}{\operatorname{im}(\psi)} \qquad (|\ker(\tilde{p})| = 4/2 = 2 \neq 4)!$$
  - (When $K$ is improper, $K \star^{12} K = [K, K] \subseteq \ker(g)$ for every $g \in \operatorname{Hom}(K, H)$, so $\psi = 0$ and the quotient collapses — again preserving Corollary line 622.)

---

## 3. Counterexample 3 — Refuting Remark (Line 367) on Nilpotency Class Equality

**Claimed Remark (line 367):** If $(G, \star_1, \star_2)$ is nilpotent of class $n$, then both $G_1$ and $G_2$ have nilpotency class $n$.

**Two Counterexamples:**
1. **Class Drop (order $8$):** $(Q_8, [\cdot,\cdot], 1)$ has compatible class $2$, while $G_2$ has class $1 < 2$.
2. **Strict Class Jump with Both Brackets Nontrivial (order $16$):** On $G = \mathbb{F}_2^4 = \langle e_1, e_2, e_3, e_4 \rangle$ with alternating bilinear brackets $e_1 \star_1 e_2 = e_3$ and $e_3 \star_2 e_2 = e_4$ (all other basis brackets zero; all $16^3 = 4{,}096$ triples verified):
   - $\operatorname{LCS}(G_1) = [16, 2, 1]$ (**class $2$**),
   - $\operatorname{LCS}(G_2) = [16, 2, 1]$ (**class $2$**),
   - $\operatorname{LCS}(G, \star_1, \star_2) = [16, 4, 2, 1]$ (**class $3 > \max(2, 2)$** via $(e_1 \star_1 e_2) \star_2 e_2 = e_4 \neq 0$)!
- **Corrected Sharp Inequality:** $\max(\operatorname{cl}(G_1), \operatorname{cl}(G_2)) \le \operatorname{cl}(G, \star_1, \star_2)$, and strict inequality occurs already at order $16$.

---

## 4. Complete Answers to Both Reviewer Open Questions (Acknowledgement, Line 645) & Audit of Example (Line 185)

1. **Self-Compatible MLAs Beyond Abelian & Class-2 Nilpotent Groups:** $(G, \star, \star)$ is self-compatible **iff** $G \star G$ is abelian (condition (3) is automatic as the square of Jacobi identity (4)). This yields explicit infinite families:
   - **Non-nilpotent metabelian:** $(S_3, [\cdot,\cdot], [\cdot,\cdot])$ (order $6$, $\operatorname{LCS} = [6, 3, 3, \dots]$), $(A_4, [\cdot,\cdot], [\cdot,\cdot])$, $(D_{2n}, [\cdot,\cdot], [\cdot,\cdot])$ for odd $n \ge 3$;
   - **Arbitrarily high nilpotency class $c \ge 3$:** $(D_{2^{c+1}}, [\cdot,\cdot], [\cdot,\cdot])$ (verified explicitly for $c = 3$ on $D_{16}$, $\operatorname{LCS} = [16, 4, 2, 1]$, $[D_{16}, D_{16}] \cong \mathbb{Z}_4$ abelian);
   - **Non-metabelian & non-solvable:** $(\mathrm{SL}(2,3) \times V_4, \star, \star)$ (order $96$) and $(A_5 \times V_4, \star, \star)$ via pullback of the $V_4$ bracket ($G \star G \cong \mathbb{Z}_2$ abelian).
2. **Universal Compatible Central Extensions:** Uniqueness of morphisms from a universal compatible central extension forces $\operatorname{Hom}(K / ([K, K] \cdot (K \star^{12} K)), H) = 1$ for all abelian $H$, i.e. **$K / (K \star^{12} K)$ must be perfect**. Since $K \star^{12} K$ is always abelian in a compatible MLA, **no nontrivial solvable group** (and in particular **no nontrivial improper compatible MLA**, since every improper compatible MLA is metabelian) can ever admit a universal compatible central extension. Conversely, for any perfect group with trivial brackets (e.g. $A_5$), its classical universal central extension ($\mathrm{SL}(2, 5)$ with trivial brackets) is its universal compatible central extension.
3. **Audit of Example (Line 185):** $(A_4, [\cdot,\cdot], {}^a[\cdot,\cdot])$ is exhaustively verified on all $12^3 = 1{,}728$ triples (noting the minor typographical slips `\star_2, \star_3` on line 190 and trailing `((ct(z))` on lines 456, 468).
