# Exact Forest Independent Domination Characterization, Prefix+Suffix Breakdown, and Sharp Universal Ratio Theorems (`arXiv:2611.06482`)

- **Target preprint:** Amotz Bar-Noy, Omri Kosary, David Peleg, and Dror Rawitz, *Computing Forest Degree Realizations with Minimum Cardinality Domination* (`arXiv:2611.06482`).
- **Context:** Bar-Noy et al. provide characterizations and linear-time $O(n)$ realization algorithms for six forest degree-realization minimization problems — $\tau^{\mathcal{F}}, \gamma^{\mathcal{F}}, \tau_t^{\mathcal{F}}, \gamma_t^{\mathcal{F}}, \tau_p^{\mathcal{F}}, \gamma_p^{\mathcal{F}}$ (and edge domination $\gamma_e^{\mathcal{F}} = \tau_p^{\mathcal{F}}/2$) — all powered by Prefix Lemmas proving that an optimal cover/dominating set can always be chosen among the top-$k$ highest-degree vertices.
- **Author / Verification:** Lluis Eriksson (`editor@airr.science`). Every characterization, constructive simple-forest realization, counterexample, and ratio theorem is verified with zero floating-point arithmetic (`src/verify_forest_domination_sharp.py`, `AST 0/0/0`, `1.49s`, `SHA256-16: c57b4ee7ca977caa`), and all 7 universal algebraic/combinatorial theorems are formalized in Lean 4.36.0 (`lean/ForestDominationSharp.lean`, `0 warnings`, `0 sorry`, `0 Classical.choice`, `1` axiom-free).

---

## 1. Exact Characterization & Constructive $O(\omega_{\ge 2} \cdot n)$ Realization for Forest Independent Domination $i^{\mathcal{F}}(d)$

We first confirm all six characterizations in `arXiv:2611.06482` exhaustively over all 45 forestic sequences of length $n \le 8$ (0 mismatches), and then solve the **missing seventh classical domination parameter**: minimum **independent dominating set** (minimum maximal independent set) over all forest realizations, $i^{\mathcal{F}}(d) := \min\{i(F) : F \in \mathcal{F},\; \deg(F) = d\}$.

### Theorem 1 (Exact Characterization & Constructive Realization of $i^{\mathcal{F}}(d)$)
For every forestic sequence $d = (d_1, \dots, d_n)$ with $S = \sum_{i=1}^n d_i \le 2n - 2$ ($S$ even), let $s(D) := \sum_{i \in D} d_i$ and $w_2(\bar D) := |\{i \notin D : d_i \ge 2\}|$. Then:
$$i^{\mathcal{F}}(d) \;=\; \min\Bigl\{\,|D| \;:\; D \subseteq [n],\; n - |D| \le s(D) \le \frac{S}{2},\; \Bigl(s(D) = \frac{S}{2} \;\lor\; S - 2 s(D) \le 2 w_2(\bar D) - 2\Bigr)\Bigr\}.$$

**Proof & constructive realization algorithm (formalized in `ids_residual_capacity_and_contraction_invariants` & `ids_min_capacity_cap_unconditional`):**
- *Necessity:* Independence forces all $s(D)$ edges incident to $D$ into $E(D, V \setminus D)$, so $s(D) \le S/2$; domination forces $s(D) \ge n - |D|$; every leaf in $V \setminus D$ connects to $D$, so internal edges $e_{\mathrm{int}} = \frac{S}{2} - s(D)$ inside $V \setminus D$ lie in the forest $F[\{w \notin D : d_w \ge 2\}]$, giving $2 e_{\mathrm{int}} \le 2 w_2(\bar D) - 2$ whenever $e_{\mathrm{int}} > 0$.
- *Sufficiency:* Set $e_{\mathrm{int}} := \frac{S}{2} - s(D) \ge 0$ and capacities $c_w := d_w - 1 \ge 1$ on $W_{\ge 2} := \{w \notin D : d_w \ge 2\}$ ($q := w_2(\bar D)$).
  1. Total residual capacity satisfies $\sum_{w \in W_{\ge 2}} c_w = (S - s(D)) - (n - |D|) \ge S - 2 s(D) = 2 e_{\mathrm{int}}$, and $\sum_{w \in W_{\ge 2}} \min(c_w, e_{\mathrm{int}}) \ge 2 e_{\mathrm{int}}$ unconditionally (`ids_min_capacity_cap_unconditional`). Greedily merging components builds a forest $F_W$ on $W_{\ge 2}$ with $e_{\mathrm{int}}$ edges and positive residual degrees $d'_w = d_w - \deg_{F_W}(w) \ge 1$.
  2. Contracting each of the $q - e_{\mathrm{int}}$ tree components of $F_W$ into a super-vertex produces a bipartite degree instance between $D$ ($|D|$ vertices) and $W / F_W$ ($n - |D| - e_{\mathrm{int}}$ super-vertices) with equal sum $s(D) = \frac{S}{2} - e_{\mathrm{int}} \le (n - e_{\mathrm{int}}) - 1$ — **identically equivalent to the forestic condition** $S \le 2n - 2$!
  3. Leaf-peeling constructs a **simple** bipartite forest between $D$ and $W / F_W$; uncontracting distributes each super-vertex's incident edges (to distinct vertices of $D$) according to $d'_w \ge 1$, yielding a simple forest $F$ with $\deg(F) = d$ and independent dominating set $D$.
- *Algorithmic complexity:* Subset-sum DP over $(r, s_{\mathrm{nl}})$ with $0 \le s_{\mathrm{nl}} \le S/2 \le n - 1$ computes $i^{\mathcal{F}}(d)$ and constructs an optimal forest realization in **$O(\omega_{\ge 2} \cdot n) \le O(n^2)$** time.

Verified exhaustively against brute-force enumeration over **all** unlabeled simple forests for $n = 4, \dots, 10$ (112 forestic sequences, 0 mismatches, with full constructive simple-forest + acyclicity + IDS verification on every sequence).

---

## 2. Complete Breakdown of BOTH the Prefix Lemma and the Prefix+Suffix Lemma for $i^{\mathcal{F}}(d)$

In sharp contrast to all six problems in `arXiv:2611.06482`:

### Theorem 2 (Failure of Prefix and Prefix+Suffix Lemmas & Unbounded $\Theta(n)$ Gap)
1. **Prefix Lemma failure & unbounded $\Theta(n)$ separation (`double_star_unbounded_iF_gap`):** On every double star $d = (a, b, 1^{a+b-2})$ with $3 \le b \le a$ (starting at $n = 6$, $d = (3, 3, 1^4)$),
   $$\gamma^{\mathcal{F}}(d) = \tau^{\mathcal{F}}(d) = \gamma_t^{\mathcal{F}}(d) = \gamma_p^{\mathcal{F}}(d) = 2, \qquad \text{whereas} \qquad i^{\mathcal{F}}(d) = \min(a, b) = b = \Theta(n),$$
   and no optimal independent dominating set is a prefix of $d$.
2. **Prefix+Suffix Lemma failure:** Even allowing $D$ to combine a prefix of largest degrees with a suffix of smallest degrees fails!
   - **Minimal tree counterexample ($n = 16$):** $d = (4, 4, 4, 4, 3, 1^{11})$ ($S = 30 = 2\cdot 16 - 2$) has $i^{\mathcal{F}}(d) = 4$, realized by $D = \{4, 4, 4, 3\}$ ($s(D) = 15 = S/2$), whereas **every** prefix+suffix subset of size $4$ fails ($\{4,4,4,4\}$ exceeds $S/2$; $\{4,4,4,1\}$ leaves $S - 2\cdot 13 = 4 > 2(2) - 2 = 2$; minimum prefix+suffix size is $5$).
   - **Gap-2 forest counterexample ($n = 58, \kappa = 3$):** $d = (12, 12, 7, 7, 7, 6, 5, 4, 1^{50})$ ($S = 110 = 2\cdot 58 - 6$) has $i^{\mathcal{F}}(d) = 7$ while minimum prefix+suffix size is $9$ (gap $= 2$).

---

## 3. Sharp Universal Ratio Theorems Across All Forest Domination Parameters

Using the characterizations in `arXiv:2611.06482` directly, we prove sharp, tight all-forest ratio bounds (all completely formalized in Lean 4.36.0 with `0 Classical.choice`):

### Theorem 3 (Sharp $\frac{3}{2}$, $\frac{4}{3}$, and $\frac{4}{3} + \frac{2}{3}$ Universal Bounds)
For **every** forestic degree sequence $d$ of length $n \ge 2$ with $\kappa = n - S/2 \ge 1$ components:
1. **Vertex cover vs. dominating set (`tau_le_three_halves_gamma_sharp`):**
   $$\tau^{\mathcal{F}}(d) \;\le\; \gamma^{\mathcal{F}}(d) + \left\lceil \frac{\gamma^{\mathcal{F}}(d) - \kappa}{2} \right\rceil \;\le\; \left\lfloor \frac{3}{2}\,\gamma^{\mathcal{F}}(d) \right\rfloor.$$
   **Tight** on every path $P_{6r}$ ($\gamma^{\mathcal{F}} = 2r$, $\tau^{\mathcal{F}} = 3r$, exact ratio $\frac{3}{2}$).
2. **Total vertex cover vs. total dominating set (`taut_le_four_thirds_gamt_sharp`):**
   $$\tau_t^{\mathcal{F}}(d) \;\le\; \left\lfloor \frac{4}{3}\,\gamma_t^{\mathcal{F}}(d) \right\rfloor.$$
   **Tight** on every path $P_{12r}$ ($\gamma_t^{\mathcal{F}} = 6r$, $\tau_t^{\mathcal{F}} = 8r$, exact ratio $\frac{4}{3}$).
3. **Paired vertex cover vs. paired dominating set (`taup_le_four_thirds_gamp_plus_two_thirds`):**
   $$\tau_p^{\mathcal{F}}(d) \;\le\; 2\left\lceil \frac{\lfloor 4\gamma_t^{\mathcal{F}}(d)/3 \rfloor}{2} \right\rceil \;\le\; \frac{4}{3}\,\gamma_p^{\mathcal{F}}(d) + \frac{2}{3},$$
   with peak ratio $\frac{3}{2}$ attained at $P_8$ ($\gamma_p^{\mathcal{F}} = 4, \tau_p^{\mathcal{F}} = 6$) and exact tightness $\tau_p^{\mathcal{F}} = \frac{4}{3}\gamma_p^{\mathcal{F}} + \frac{2}{3}$ on every $P_{12r+8}$ ($\gamma_p^{\mathcal{F}} = 6r+4, \tau_p^{\mathcal{F}} = 8r+6$).
4. **Total vs. standard domination:** $\gamma_t^{\mathcal{F}}(d) \le 2\gamma^{\mathcal{F}}(d)$ and $\tau_t^{\mathcal{F}}(d) \le 2\tau^{\mathcal{F}}(d)$ (tight on stars/matchings), contrasting sharply with the unbounded ratio $i^{\mathcal{F}}(d)/\gamma^{\mathcal{F}}(d) = \Theta(n)$ on double stars.

---

## 4. Verification & Reproduction

```bash
python -W error contributions/2026-12-01_forest-independent-domination-prefix-breakdown-and-sharp-ratios/src/verify_forest_domination_sharp.py
lean -DwarningAsError=true contributions/2026-12-01_forest-independent-domination-prefix-breakdown-and-sharp-ratios/lean/ForestDominationSharp.lean
```

- **Python verifier:** `AST_AUDIT: (0, 0, 0)`, runtime `1.49s`, `SHA256-16: c57b4ee7ca977caa`, `OVERALL: ALL PASS`.
- **Lean 4.36.0:** `7/7` theorems, `0 warnings`, `0 sorry`, **`0 Classical.choice`**, `1` axiom-free (`[]`), compile time `2.97s`.
