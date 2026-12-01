# Local Homology of Path Complexes: Resolving Open Questions 11.2, 11.3, and 11.4 (Functional Shared-Endpoint Mapping Cone, Critical Shell-Coupling Criterion, and Local-Event Filtration Reduction)

- **Target paper:** Jian Liu & Kefeng Liu, *"On the local homology of path complexes"* (`arXiv:2611.41724`).
- **Sweep / Contrib / Opportunity:** Sweep #154 / Contrib #157 / `OPP-2026-12-01-177`.
- **Verification:**
  - Pure-stdlib zero-float exact rational ($\mathbb{Q}$) GLMY path homology verifier: `src/verify_local_glmy_questions.py` (`python -W error`, `OVERALL: ALL PASS`, SHA-256 `ebc21337af0a80f2ab1aefad9eca814cc9347a680f655d375e681ad85a22f92c`).
  - Zero-dependency Lean 4.36.0 proof: `lean/LocalGLMYQuestions.lean` (`-DwarningAsError=true`, `EXIT 0`, `7/7` theorems, **`4/7` completely 0-axiom**, **`0 Classical.choice`**, `0 sorry`, `0 warnings`).

---

## Main Results

We directly resolve **three of the five explicit open questions** posed in Section 11 (`sec:future`) of `arXiv:2611.41724`.

### 1. Resolution of `Question 11.3` (*Gluing beyond matchings*) — Functional Shared-Endpoint Mapping-Cone Theorem

In Section 7 (`Theorem thm:matching-cone`, `Theorem thm:matching-local-cone`), the authors model gluing two disjoint digraphs $A, B$ along a *matching* (injective interlayer edges) by a mapping cone, and ask in `Question 11.3` how to extend this chain model to interlayer edges with **shared endpoints**.

**Theorem 1 (Functional Shared-Endpoint Mapping-Cone Theorem):**
Let $A, B$ be disjoint finite digraphs, let $B_0 \subseteq B$ be an induced **right-closed** subdigraph of $B$ (no edge leaves $B_0$ to $V(B) \setminus V(B_0)$), and let $g : B_0 \to A$ be **any** digraph morphism ($u \to v$ in $B_0 \implies g(u) = g(v)$ or $g(u) \to g(v)$ in $A$), permitting arbitrary many-to-one shared sources in $A$. Form $G = A \cup_g B$ with interlayer edges $\{(g(b), b) : b \in V(B_0)\}$.
1. **Global Chain Isomorphism:** The digraph map $\psi : B_0 \Box \{0 \to 1\} \to G$ ($\psi(b, 0) = g(b), \psi(b, 1) = b$) induces the generalized prism operator $h(e_{b_0\cdots b_k}) = \sum_{i=0}^k (-1)^i e_{g(b_0)\cdots g(b_i) b_i\cdots b_k}$ (regular chains), satisfying $\partial h + h\partial = j_B - g_\#$ (`prism_degree1_homotopy_int`, 0-axiom). Projection onto single-$A$-vertex crossing paths proves $h$ is injective; minimal-$A$-prefix elimination via unique incoming interlayer entry (`functional_gluing_unique_entry`, 0-axiom) proves surjectivity, yielding a natural chain isomorphism
   $$\Phi : \operatorname{Cone}\!\bigl((-g_\#, j_B) : \Omega_*(B_0) \to \Omega_*(A) \oplus \Omega_*(B)\bigr) \xrightarrow{\cong} \Omega_*(G).$$
2. **Local Chain Isomorphism:** For any marked set $T \subseteq V(G)$ with $T_A = T \cap V(A)$, $T_B = T \cap V(B)$, and $U_T = (T \cap V(B_0)) \cup g^{-1}(T_A)$,
   $$Q_*(G, T) \cong \operatorname{Cone}\!\bigl(f_T : Q_*(B_0, U_T) \to Q_*(A, T_A) \oplus Q_*(B, T_B)\bigr)$$
   (dual theorem for left-closed $A_0 \subseteq A$ and shared targets!).
3. **Exact Sharpness of Both Hypotheses:** Verified on **8 diverse shared-endpoint digraphs** (multi-fiber stars, non-injective cylinders, partial right-closed subdigraphs, diamonds, triangles, squares $Q_2 \to P_2$, cones, cycles) over exact $\mathbb{Q}$ (verifying both exact chain dimensions, local cone dimensions, and $\partial h + h\partial = j_B - g_\#$ on every basis vector), plus **two minimal 4-vertex obstructions** (`concrete_shared_gluing_and_obstructions_cert`, 0-axiom): `Complete join P_2 * P_2` (non-functional $\implies \ker \Phi_2 \ne 0$: `[4,6,4,1]` vs `[4,6,5,2]`) and `Open fan diamond` (non-right-closed $\implies \operatorname{coker} \Phi_2 \ne 0$: `[4,4,1,0]` vs `[4,4,0,0]`).

---

### 2. Resolution of `Question 11.2` (*The stabilization radius*) — Critical Shell-Coupling Characterization

In `Question 11.2`, the authors ask for a characterization, in terms of allowed paths and their faces, of when the surjection $\LH_r(P_r, T) \to \LH_r(P, T)$ is injective (stabilizing at radius $r$ instead of $r + 1$).

**Theorem 2 (Critical Shell-Coupling Theorem):**
1. **Non-Critical Exclusion (`critical_sphere_floor_bound`):** For every endpoint pair $(a, b)$ with $d(a, T) + d(b, T) \le r$, every vertex $x_i$ of every allowed $(r+1)$-path from $a$ to $b$ satisfies $d(x_i, T) \le \lfloor (2r+1)/2 \rfloor = r$, so $c_{a,b} \in \Omega_{r+1}(P_r)$ automatically!
2. **Critical-Sphere Decomposition & Unique Shell Contact (`critical_sphere_unique_shell_index`, `critical_sphere_interior_exclusion`):** Setting $\Omega^{\mathrm{crit}}_{r+1}(P, T) := \bigoplus_{d(a,T)+d(b,T)=r+1} \Omega_{r+1}(P_{r+1})_{a,b}$, we obtain the exact decomposition
   $$\Omega_{r+1}(P_{r+1}) = \Omega_{r+1}(P_r) + \Omega_{r+1}(P_{r+1} - T) + \Omega^{\mathrm{crit}}_{r+1}(P, T),$$
   where any path in a critical component reaching the outer shell $S_{r+1}(T)$ does so at the **unique index $i^* = d(b, T)$** (and for interior critical pairs $1 \le d(a,T), d(b,T) \le r$, no path can touch both $T$ and $S_{r+1}(T)$).
3. **Exact Criterion & Degree-1 Diamond Classification:** $\LH_r(P_r, T) \to \LH_r(P, T)$ is injective **if and only if** $\partial(\Omega^{\mathrm{crit}}_{r+1}(P, T)) \subseteq \partial(\Omega_{r+1}(P_r)) + \Omega_r(P - T)$. At $r = 1$ on digraphs, the only obstructions are bypass diamonds ($a \to v \to b, a \to w \to b$ with $w \in S_2(v)$) and outgoing/incoming diamonds ($v \to x_i \to b$ with $b \in S_2(v)$), verified over exact $\mathbb{Q}$.

---

### 3. Resolution of `Question 11.4` (*Vertex deletion in filtrations*) — Local-Event Filtration Reduction

In `Question 11.4`, the authors ask when changes near $T$ identify a proper subset of filtration parameters at which testing acyclicity of $\mathcal{I}_*(G_t; \{v\}_{v \in T})$ suffices for the entire filtration $(G_t)_{t=0}^M$.

**Theorem 3 (`filtration_local_event_reduction`, 0-axiom Lean 4):**
By `Theorem thm:chain-locality` and the Five Lemma applied to $0 \to Q_*(-, T) \to \bigoplus_{v \in T} Q_*(-, v) \to \mathcal{I}_* \to 0$, interaction homology $H_q(\mathcal{I}_*(G_t; \{v\}_{v\in T}))$ for $0 \le q \le r$ is completely determined by the local ball $G_t[N_{r+1}^{G_t}(T)]$. Consequently, testing acyclicity up to degree $r$ reduces **exactly** to the local-ball event subset
$$E_{r+1}(T) := \{0\} \cup \bigl\{t \ge 1 : G_t[N_{r+1}^{G_t}(T)] \ne G_{t-1}[N_{r+1}^{G_{t-1}}(T)]\bigr\}$$
(and for lattice digraphs in $\mathbb{Z}^n$, all-degree acyclicity reduces to the fixed $3^n$-box event set $E_{\mathrm{box}}(T)$). Verified on a 10-step digraph filtration over exact $\mathbb{Q}$ (`6/10` local events, all `4/4` non-events strictly invariant).

---

## Reproducibility

```bash
python -W error contributions/2026-12-01_local_glmy_shared_gluing_shell_and_filtration/src/verify_local_glmy_questions.py
lean -DwarningAsError=true contributions/2026-12-01_local_glmy_shared_gluing_shell_and_filtration/lean/LocalGLMYQuestions.lean
```
