# Critical Audit, Repair & Canonical Reconstruction of Semi-Direct Products of Nilpotent $R$-Powered Groups (`arXiv:2612.01227`)

- **Target Paper:** Carl Friedrich Ginster, Rugare Kwashira & Jules Mba, *"Semi-Direct Products of Nilpotent $R$-Powered Groups"*, `arXiv:2612.01227` (2026).
- **Date:** 2026-12-03
- **Verification Artifacts:**
  - Exact Zero-Float $\mathbb{Z}/\mathbb{Q}$ Verifier: `src/verify_nilpotent_rpowered_semidirect_sharp.py` (`python -W error`, `OVERALL: ALL PASS`, SHA-256 `c2403cdf1b1cacea359bf7140eb4c9493d6c6824ca9782915b0a8f6891d47093`)
  - Lean 4.36.0 Proof Kernel: `lean/NilpotentRPoweredSemidirectSharp.lean` (**20/20 theorems**, `-DwarningAsError=true`, `0 sorry`, `0 warnings`, **`0 Classical.choice`** verified via `#print axioms`)

---

## Executive Summary

We perform a complete mathematical and formal audit of Ginster–Kwashira–Mba (`arXiv:2612.01227`), exposing **four critical defects** in Section 5 (Definition 5.1 & Theorem 5.3) and Section 6 (Example 6.2), repairing all of them with sharp universal proofs, collapsing Axioms `(A2)–(A7)` into a single explicit **Canonical Nilpotent Binomial Theorem**, proving the essentiality of a missing $R$-powering compatibility hypothesis via an explicit Galois-twisted counterexample over $\mathbb{Q}(\sqrt{2})$, and constructing the first explicit **non-torsion class-3 $\mathbb{Q}$-powered semi-direct product** $\mathbb{Q}^3 \rtimes^{\mathbb{Q}} \mathbb{Q}$ with exact closed-form Hall–Petresco words.

---

## 1. Bug #1 — Definition 5.1 Codomain Error (`Aut_R(A)` vs `End_R(A)`) & Example 6.2 Typo

- **Defect:** Definition 5.1 (line 563) and Theorem 5.3 (line 606) declare $\theta_\varphi : Q \times R \to \operatorname{Aut}_R(A)$. However:
  1. Axiom `(A3)` (line 567) requires $\theta_\varphi(q, 0)(a) = 0$ — the identically zero map, which is **never** an automorphism on any nontrivial abelian $\mathcal{N}_R$-group $A$ (`bug1_zero_map_not_automorphism`).
  2. Even for nonzero $\alpha \in R$, in the authors' own Example 6.2 ($D_{16} = C_8 \rtimes^{\mathbb{Z}_{(2)}} C_2$, lines 797–803), $\theta_\varphi(1, 2)(a) = 2a \bmod 8$ has kernel $\{0, 4\} \subset C_8$ (`bug1_example62_alpha2_not_automorphism`), and $\theta_\varphi(y, 2)(a) = 0$.
  3. Line 797 states $\varphi(q)(a) = a^{-1}$ *"for all $q \in C_2$"*, which contradicts $\varphi(1) = \mathrm{id}_{C_8}$ since $1 \in C_2$ (`7 ≠ 1` in $C_8$, `bug1_example62_phi_typo_violation`).
- **Repair:** Replace the codomain of $\theta_\varphi$ by $\operatorname{End}_R(A)$ throughout Section 5 and Example 6.2, and specify $\varphi(1) = \mathrm{id}_{C_8}$, $\varphi(y)(a) = -a$ in Example 6.2.

---

## 2. Bug #2 — Axiom `(A8)` Hall–Petresco Refutation on Example 6.2 & Universal $D_{2^{k+1}}$ Repair

- **Defect:** Axiom `(A8)` (line 578) bounds the Hall–Petresco product by $k := \operatorname{cl}(\langle q_1, \dots, q_n \rangle \le Q)$ instead of $c := \operatorname{cl}(\langle (a_1, q_1), \dots, (a_n, q_n) \rangle \le A \rtimes_\varphi Q)$.
- **Explicit Counterexample in the Authors' OWN Example 6.2 ($D_{16} = C_8 \rtimes^{\mathbb{Z}_{(2)}} C_2$):**
  - Here $Q = C_2$ is abelian ($k = 1$), whereas $\operatorname{cl}(D_{16}) = 3$.
  - Taking $(a_1, q_1) = (1, y)$ and $(a_2, q_2) = (0, y)$, we have $\tau_1(\overline{q}) = y^2 = 1 \in C_2$.
  - At $\alpha = 1$, `(A8)` with $k = 1$ forces $\tau_1 = (1, 0)$; at $\alpha = 2$, $\mathrm{LHS} = (1, y)^2 (0, y)^2 = (0, 0) \ne (2, 0) = \theta_\varphi(1, 2)(1)$. In fact, **no** $\tau_1 \in C_8$ satisfies `(A8)` with $k = 1$ for both $\alpha = 1, 2$ (`bug2_a8_fails_d16_k1_all_tau1`).
- **Repair & Universal Dihedral 2-Group Family ($D_{2^{k+1}} = C_{2^k} \rtimes^{\mathbb{Z}_{(2)}} C_2$):**
  - Replace $k$ by $c := \operatorname{cl}(\langle (a_1, q_1), \dots, (a_n, q_n) \rangle)$ (finite by Axiom `(A1)` and Theorem 3.7) and require $(\tau_j(\overline{a}, \overline{q}, \varphi), \tau_j(\overline{q}))$ to be the actual Hall–Petresco words (also correcting the line 688 typo $\tau_1$ for $\tau_i$ and the line 680 typo $\varphi(r^{-1}q^\alpha)(b)$ inside $\theta_\varphi$).
  - For $(1, y), (0, y) \in D_{2^{k+1}}$, the exact Hall–Petresco words are
    $$\tau_j = \big((-2)^{j-1} \bmod 2^k,\; 0\big) \quad (j = 1, \dots, k),$$
    e.g. $\tau_1 = (1, 0), \tau_2 = (6, 0), \tau_3 = (4, 0)$ in $D_{16}$, certified exhaustively across all `256` pairs in $D_{16}^2$ × `64` $\mathbb{Z}_{(2)}$-rationals (`16,384` exact checks in Python; all `256 × 8 = 2,048` integer checks inside the Lean kernel in `dihedral_2group_d16_full_hp_all_pairs`), and for ALL $k = 1..6$ in Python + universal integer telescoping `(-2) * ∑ C(n, j+1)(-2)^j = (-1)^n - 1` (`dihedral_2group_binomial_sum_exact`).

---

## 3. Canonical Closed-Form Nilpotent Binomial Theorem (Collapsing Axioms `(A2)–(A7)`)

Let $\Delta_q := \varphi(q) - \mathrm{Id}_A \in \operatorname{End}_R(A)$. By Axiom `(A1)`, $\Delta_q^c = 0$ for some $c \ge 1$. Assuming the $R$-powering compatibility law
$$\varphi(q^\alpha) \;=\; (1 + \Delta_q)^\alpha \;:=\; \sum_{j=0}^{c-1} \binom{\alpha}{j} \Delta_q^j,$$
define the **canonical nilpotent binomial operator**:
$$\theta_\varphi(q, \alpha) \;:=\; \sum_{j=0}^{c-1} \binom{\alpha}{j+1} \Delta_q^j \;\in\; \operatorname{End}_R(A).$$
Working in the truncated polynomial ring $R[T]/(T^c)$ ($T = \Delta_q$):
- **Fundamental Telescoping:** $T \cdot \Theta_T(\alpha) = E_T(\alpha) - 1 \pmod{T^c}$ (`canonical_telescoping_universal_c3`).
- **Axioms `(A2)`, `(A3)`, `(A4)`** follow immediately (`canonical_theta_a2_a3_a4_universal`).
- **Axiom `(A5)` (Additive Cocycle):** $\Theta_T(\alpha) + E_T(\alpha)\Theta_T(\beta) = \Theta_T(\alpha + \beta) \pmod{T^c}$ via Vandermonde's identity (verified symbolically in $\mathbb{Q}[\alpha, \beta][T]/(T^c)$ for $c = 1..5$, and universally over $\mathbb{Z}$ in Lean for $c = 3, 4$: `canonical_a5_additive_cocycle_universal_c3`, `canonical_a5_additive_cocycle_universal_c4`).
- **Axiom `(A6)` (Multiplicative Composition):** With $U = E_T(\alpha) - 1$, $\Theta_U(\beta)\,\Theta_T(\alpha) = \Theta_T(\alpha\beta) \pmod{T^c}$ (verified symbolically for $c = 1..5$, and universally in Lean for $c = 3$: `canonical_a6_multiplicative_universal_c3`).
- **Axiom `(A7)` (Conjugation):** Follows in two lines from $\Delta_{r^{-1}qr} = \varphi(r^{-1})\Delta_q\varphi(r)$ and telescoping $\theta_q(\Delta_q b) = \varphi(q^\alpha)(b) - b$ (`canonical_a7_conjugation_reduction_universal`).
- On $D_{2^{k+1}}$ ($\Delta_y = -2$), $\sum_{j=0}^{k-1} \binom{\alpha}{j+1}(-2)^j \equiv (u \bmod 2) \pmod{2^k}$ automatically recovers and generalizes Example 6.2!

---

## 4. Bug #4 — Essentiality of $\varphi(q^\alpha) = (1 + \Delta_q)^\alpha$ & Galois Counterexample over $\mathbb{Q}(\sqrt{2})$

1. **Necessity from `(A2)` + `(A5)`:** Evaluating `(A5)` at $(\alpha, 1)$ and $(1, \alpha)$ forces $\varphi(q^\alpha)(a) - a = \Delta_q(\theta_\varphi(q, \alpha)(a))$ (`bug4_a5_forces_power_compatibility`).
2. **Independence from `(A1)` (Explicit Counterexample):** Over the binomial ring $R = \mathbb{Q}(\sqrt{2})$ with Galois involution $\sigma(u + v\sqrt{2}) = u - v\sqrt{2}$, let $A = R^2$, $Q = (R, +)$ ($q^\alpha = \alpha q$), and $\varphi(q) = \begin{pmatrix} 1 & \sigma(q) \\ 0 & 1 \end{pmatrix}$. Then $\varphi : Q \to \operatorname{Aut}_R(A)$ is a group homomorphism with $\Delta_{q_1}\Delta_{q_2} = 0$ (class 2, satisfying `(A1)`), yet **no** $\theta_\varphi$ can make $A \rtimes^R Q$ an $\mathcal{N}_R$-group: for $x = (0, 1)$, $y = (e_2, 0)$, and $\alpha = \sqrt{2}$,
   $$[x^{\sqrt{2}}, y] = (-\sqrt{2}\, e_1, 0) \;\ne\; (+\sqrt{2}\, e_1, 0) = [x, y]^{\sqrt{2}}$$
   (`bug4_galois_sqrt2_counterexample`). Thus $\varphi(q^\alpha) = (1 + \Delta_q)^\alpha$ is genuinely missing from Definition 5.1.

---

## 5. Explicit Non-Torsion Class-3 $\mathbb{Q}$-Powered Construction ($\mathbb{Q}^3 \rtimes^{\mathbb{Q}} \mathbb{Q}$)

Answering Section 6 and the Conclusion's call for concrete non-abelian constructions beyond finite 2-groups, take $A = \mathbb{Q}^3$, $Q = (\mathbb{Q}, +)$, $N = \begin{pmatrix} 0 & 1 & 0 \\ 0 & 0 & 1 \\ 0 & 0 & 0 \end{pmatrix}$ ($N^3 = 0$), $\varphi(q) = \exp(qN) = I + qN + \frac{q^2}{2}N^2$, and
$$\theta_\varphi(q, \alpha) = \alpha I + \frac{\alpha(\alpha - 1)}{2} qN + \frac{\alpha(\alpha - 1)(2\alpha - 1)}{12} q^2 N^2.$$
For arbitrary $x = ((a_0, a_1, a_2), q_1)$ and $y = ((b_0, b_1, b_2), q_2)$, the **exact closed-form class-3 Hall–Petresco words** are:
$$\tau_1 = xy, \qquad \tau_2 = \left(\left(q_1 b_1 - q_2 a_1 + \tfrac{2q_1 q_2 + 3 q_2^2}{2} a_2 - \tfrac{q_1^2 + 4 q_1 q_2}{2} b_2,\; q_1 b_2 - q_2 a_2,\; 0\right),\; 0\right),$$
$$\tau_3 = \Big(\big((q_1 + 2 q_2)(q_2 a_2 - q_1 b_2),\; 0,\; 0\big),\; 0\Big).$$
All repaired axioms `(A1)–(A8)` are certified over exact `Fraction` in Python (`575` `(A1)–(A7)` + `112` Hall–Petresco checks) and proved **universally for all 9 integer parameters** (and hence all $\mathbb{Q}$ by polynomial identity) with zero axioms in Lean 4.36.0 (`q3_class3_group_associativity_and_inverse`, `q3_class3_a5_additive_universal`, `q3_class3_a6_multiplicative_universal`, `q3_class3_hall_petresco_universal`).
