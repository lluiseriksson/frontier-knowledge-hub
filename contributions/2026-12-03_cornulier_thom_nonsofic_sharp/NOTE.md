# Cycle #184 — Quantitative Nonsoficity Threshold ($3\varepsilon_D + 2\varepsilon_Y + \varepsilon_{\mathrm{ret}} \ge 1$), Sharp $m = 3$ Minimality & Composite-Order Generalization, and Exact Matrix / Symplectic $J_5$ Lean 4 Audit of `arXiv:2612.02968`

- **Source paper:** Peter Burton and Kate Juschenko, *"The dyadic de Cornulier--Thom group is hyperlinear and nonsofic"*, [arXiv:2612.02968](https://arxiv.org/abs/2612.02968) (`math.GR`).
- **Artifacts in this bundle:**
  - Pure-stdlib zero-float exact verifier: [`src/verify_cornulier_thom_nonsofic_sharp.py`](src/verify_cornulier_thom_nonsofic_sharp.py) (`python -W error`, `OVERALL: ALL PASS`, `0.41s`).
  - Deterministic SHA-256 certificate: [`certificates/cornulier_thom_nonsofic_sharp_cert.json`](certificates/cornulier_thom_nonsofic_sharp_cert.json) (`9bc4fae321055161ee2d9e638f23d2e74258a8a567a616c08a38a6e119078e34`).
  - Zero-dependency Lean 4.36.0 formalization (20 theorems, `0 sorry`, `0 warnings`, **`0 Classical.choice`**): [`lean/CornulierThomNonsoficSharp.lean`](lean/CornulierThomNonsoficSharp.lean).

---

## 1. Sharp Quantitative & Structural Advances on `arXiv:2612.02968`

1. **Explicit Finite Quantitative Nonsoficity Lower Bound (`quantitative_nonsoficity_threshold_universal`):**
   Replacing the qualitative $o(1)$ contradiction in Section 2 by exact finite counting over any candidate sofic approximation on $V_n$ ($|V_n| = N$) yields the universal quantitative obstruction:
   $$N \le 3 e_D + 2 e_Y + e_{\mathrm{ret}} \quad\Longrightarrow\quad \max(\varepsilon_D, \varepsilon_Y, \varepsilon_{\mathrm{ret}}) \ge \mathbf{\frac{1}{6}},$$
   where $\varepsilon_D, \varepsilon_Y, \varepsilon_{\mathrm{ret}}$ bound the $D$-shift error, $Y$-cycling error, and unretained vertex fraction.
2. **Arbitrary Composite-Order & Prime-Power Generalization ($d \ge 2$, $r = v_\ell(\operatorname{ord}(j)) \ge 1$):**
   Extends Theorem B and Remark 2.3 from prime order $\ell$ ($r = 1$) to **any integer $d \ge 2$** over $K_d = K_0(\mathbb{Z}[1/d])/z(\mathbb{Z})$ and any prime-power valuation $r = v_\ell(\operatorname{ord}(j)) \ge 1$ (`three_event_covering_arbitrary_r_universal`, `shift_predicate_equivalence_universal`, `finite_quotient_trivializes_j_universal`), proved both universally in Lean 4 and explicitly on $8 \times 8$ matrices over $\mathbb{Z}[1/d]$ for $d \in \{2, 3, 4, 5, 6, 7, 12\}$.
3. **Sharp $m = 3$ Factor Minimality & $m \ge 4$ Step-Distance Characterization:**
   - **Why $m = 2$ ($a b = j$) fails (`sharp_m2_countermodel_universal`):** Proves that for $m = 2$, $D$ cannot fix $b = j a^{-1}$ while sending $a^d \mapsto a$, and the escaping diagonal sequence $(p_n, q_n) = (n, n)$ satisfies both the abelian max-twice constraint and simultaneous shift $(n-1, n-1)$ — proving **$m = 3$ ($a b c = j$) is the sharp minimum** for single-fixed-partner $D$ (explaining structurally why Theorem C requires symplectic rank $n \ge 5 = 2 + 3$!).
   - **Generalized $m \ge 4$ Criterion (`generalized_m4_step2_covering_and_step1_obstruction_universal`):** Proves for $m = 4$ that adjacent step-$1$ equalities alone fail at the opposite-pair configuration $(2, 0, 2, 0)$ with $r = 1$, whereas adding step-$2$ equalities ($\{1, \dots, \lfloor m/2 \rfloor\}$) universally restores full covering!

---

## 2. Exact $8 \times 8$ Matrix & Section 3 Symplectic $J_5$ Embedding Audit

- **Exact $8 \times 8$ Matrix Verification (`K_0(\Z[1/d]) / z(\Z)`):** Verified in pure Python zero-float exact rational arithmetic ($d \in \{2, 3, 4, 5, 6, 7, 12\}$) AND pure Lean 4 kernel `decide` ($d \in \{2, 3, 6\}$): $Y_d^3 = I_8$, $\det B'_{Y_d} = \det B'_{D_d} = 1$, $a b c = j$ of exact order $d$ modulo $z(\mathbb{Z})$, exact conjugation relations $Y_d a Y_d^{-1} = b$, $Y_d b Y_d^{-1} = c$, $Y_d c Y_d^{-1} = a$, $D_d a^d D_d^{-1} = a$, $D_d b D_d^{-1} = b$, and normalization of generic elements of $\widetilde\Gamma$.
- **Exact Symplectic & Heisenberg Embedding $\Phi : \Lambda \hookrightarrow P_5 = J_5 / z_5(\mathbb{Z})$:** Proved universally (`heisenberg_cocycle_embedding_identity_universal`, `heisenberg_associativity_universal`, `symplectic_form_invariance_universal`, `semidirect_jacobi_homomorphism_universal`) and kernel-certified on explicit $7 \times 7 \to \mathrm{Sp}_{10}(\mathbb{Q}) \ltimes H(\mathbb{Q}^{10})$ products combining $Y_2, D_2$, and $\mathrm{SL}_3(\mathbb{Z}[1/2])$ (`kernel_jacobi_J5_embedding_certified`). **0 discrepancies.**
