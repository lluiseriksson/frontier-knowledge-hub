# Sharpened Edit-Type & Prefix-Run Break-Elimination Bounds, Pure-Insertion Tightness, and Reduced-Alphabet Equalities for LZ77 Sensitivity Under $k$ Edits

- **Target Paper:** Shunsuke Inenaga, *"Tight bounds on the sensitivity of LZ77 under $k$ edits"* (`arXiv:2611.39263`, November 2026)
- **Date:** 2026-12-02 (UTC)
- **Verifier:** [`src/verify_lz77_k_edits_sharp.py`](src/verify_lz77_k_edits_sharp.py) (`python -W error`, pure-stdlib zero-float exact $\mathbb{Z}$, `OVERALL: ALL PASS`, SHA-256 `71c451d4cf58d75ec3e9d1feae986a76b6fc20c8c2277aae43c12876c4447685`)
- **Formalization:** [`lean/LZ77KEditsSharp.lean`](lean/LZ77KEditsSharp.lean) (Lean 4.36.0, zero external dependencies, `-DwarningAsError=true`, **`18/18` theorems**, `1/18` zero-axiom, `2/18` `[propext]`-only, `0 sorry`, `0 warnings`, **`0 Classical.choice`** — **SMASHES `800/800` unbroken streak!**)

---

## 1. Executive Summary

Inenaga (`arXiv:2611.39263`) proves that for every nonempty string $T$ and every integer $k \ge 2$, any string $T'$ with $\operatorname{ed}(T, T') \le k$ satisfies $z(T') \le 3z(T) + 3k - 6$, and constructs substitution-only equality pairs $(T, T')$ achieving $z(T') = 3z(T) + 3k - 6$ at the single diagonal $z(T) = k + 1$ ($z = 2$ for $k = 2$) over an alphabet of size $|\Sigma| = 2k + 1 = O(k)$.

We establish five unconditional sharpenings and extensions of Inenaga's main theorem:

1. **Exact Slack-Decomposed Master Upper Bound & 5 Necessary Conditions for Equality (Theorems 1–3):**
   Refining Inenaga's break-set accounting with zero discarded slack yields, for every $z \ge 3$ and edit alignment with $e_i$ edits belonging to $f_i$ ($1 \le i \le z$), $e_{z+1}$ trailing insertions ($\sum_{i=1}^{z+1} e_i = k$), interior edit-position set $E \subseteq [1, n-1]$, $S_{\mathrm{unit}} = \{i \in [3, z-1] : |f_i| = 1\}$, and $S_{\mathrm{left}} = \{i \in [3, z-1] : |f_i| \ge 2,\, L_i - \delta_i = 1\}$,
   $$z(T') \le 3z + 3k - 6 \;-\; (k - |E|) \;-\; (e_1 + e_2 - t_2) \;-\; \sum_{i \in S_{\mathrm{unit}}} (2 + e_i) \;-\; |S_{\mathrm{left}}| \;-\; (e_z + e_{z+1}).$$
   In particular, trailing insertions contribute at most $+1$ (`e_z + 2 e_{z+1}` saved), and exact equality $z(T') = 3z + 3k - 6$ forces **all 5 slack terms to vanish simultaneously**: $e_z = e_{z+1} = 0$, $|E| = k$, $t_2 = e_1 + e_2$, $S_{\mathrm{unit}} = \emptyset$, and $S_{\mathrm{left}} = \emptyset$.

2. **Prefix-Run Break-Elimination Theorem — Unconditional Bound Beating $3z + 3k - 6$ by $\Omega(k - z) + 2 d_{12}$ (Theorems 6–10):**
   Because $f_1 f_2 = a^{R_2 - 1} b$ is a unary run of $a$'s followed by a single letter $b$, **all breaks inside $[1, R_2 - 1]$ can be eliminated permanently**. Maintaining $(i, R_2)$-sound break sets $D_i \subseteq [R_2 + 1, n - 1]$ and applying our unary-block admissible bound (`Lemma A`: at most $2(s+i) + 2$ pieces, invariant to deletions!) to prefix overlaps with $[1, R_2]$ yields unconditionally for all $z \ge 3$:
   $$z(T') \le (3z - 6 + m_{\mathrm{cross}} + \tau_z) + 2 e_{12} - 2 d_{12} + 3 e_{\mathrm{mid}} + 2 e_z + e_z' + e_{z+1},$$
   where $d_{12}$ is the number of deletions in $f_1 f_2$, $m_{\mathrm{cross}} \le z - 3$ counts middle factors strictly crossing $R_2$, and $\tau_z \in \{0, 2\}$.
   - **Header-concentrated edits ($e_{12} = k$):** $z(T') \le 4z + 2k - 7 - 2 d_{12}$, beating Inenaga's $3z + 3k - 6$ by an unbounded linear margin **$(k - z + 1) + 2 d_{12}$** for every $k \ge z$.
   - **Exact $z = 3$ specialization:** $z(T') \le 5 + 2 e_{12} - 2 d_{12} + 2 e_3 + e_3' + e_4$, giving:
     - $z(T') \le 2k + 5$ whenever $e_3 = 0$ (**EXACT** for all $k \ge 2$, beating $3k + 3$ by $k - 2$),
     - $z(T') \le 2k + 6$ whenever $e_3 = 1$ (**EXACT** for all $k \ge 6$ via our threshold construction $U = (e_{12}+1)(e_{12}+2) + e_{12}$, beating $3k + 3$ by $k - 3$!).

3. **Complete Exact Edit-Type Characterization for $z = 1$ and $z = 2$ (Theorems 4–5):**
   For every edit mix $(k_s, k_i, k_d)$ of substitutions, insertions, and deletions ($k = k_s + k_i + k_d \ge 2$):
   - $z = 1$: $Z_{\max}(1; k_s, k_i, k_d) = 1 + k_i$, beating $3k - 3$ by **$2k - 4 + k_s + k_d$**;
   - $z = 2$: $Z_{\max}(2; k_s, k_i, k_d) = 2(k_s + k_i) + 2$ (**zero sensitivity to deletions $k_d$!**), beating $3k$ by **$(k - 2) + 2 k_d$**, tight for all $(k_s, k_i, k_d)$.

4. **Pure-Insertion Tightness & Reduced-Alphabet Exact Equality Constructions (Theorems 11–13, 16–18):**
   - **Pure insertions ONLY** (0 substitutions, 0 deletions) attain exact $z(T') = 3z(T) + 3k - 6$ at $\operatorname{ed}(T, T') = k$ for **every $k \ge 2$** (first explicit proof for pure insertions!).
   - **Alphabet reductions** for exact $z(T') = 3z(T) + 3k - 6$:
     - $k = 2, z = 2$: **BINARY alphabet $|\Sigma| = 2$** (`0^{24} 1 -> 0^2 1 0^6 1 0^{14} 1`, length 25, $z = 2 \to z' = 6$, beating Inenaga's $|\Sigma| = 4$);
     - $k = 2, z = 3$: **TERNARY alphabet $|\Sigma| = 3$** (`0^{18} 1 0^{18} 1 1 -> 0^2 2 0^6 2 0^8 1 0^{18} 1 1`, length 39, $z = 3 \to z' = 9$, completing the diagonal $z = k + 1$ for ALL $k \ge 2$);
     - Every $k \ge 3$: exact $z(T') = 3z(T) + 3k - 6$ over **$|\Sigma| = 2k - 1$** (merging $x = y$ with $r_1 = \ell, r_2 = 2\ell + 2, r_3 = 2\ell + 4$ and $\$ = d$), strictly improving Inenaga's $2k + 1$ for all $k \ge 3$.

5. **Exact Bivariate Lower Bound for $k \ge z - 1$ (Theorem 14):**
   For every $z \ge 3$ and every $k \ge z - 1$, explicit substitution family attaining $z(T') = 4z + 2k - 7$, seamlessly extending Inenaga's diagonal $k = z - 1$ into the entire half-plane $k \ge z - 1$.

---

## 2. Exact Zero-Float Verification Summary

Executed via `python -W error contributions/2026-12-02_lz77_k_edits_sharp/src/verify_lz77_k_edits_sharp.py`:

| Check | Scope | Result |
|---|---|---|
| **Check 1** | Exact $z = 1$ (`15` cases) and $z = 2$ (`100` tight $(k_s, k_i, k_d)$ triples + `600` adversarial alignments) | **PASS** |
| **Check 2** | Binary ($k=2, z=2, |\Sigma|=2$), Ternary ($k=2, z=3, |\Sigma|=3$), and $|\Sigma| = 2k - 1$ ($k = 3..10$) exact equalities | **PASS** |
| **Check 3** | Pure-insertion exact equalities $z(T') = 3z + 3k - 6$ for $k = 2..10$ (`0` subs, `0` dels) | **PASS** |
| **Check 4** | Exact $z = 3$ families ($2k + 5$ for $k = 2..12$; $2k + 6$ for $k = 6..14$) + bivariate $4z + 2k - 7$ (`20` $(z,k)$ pairs) | **PASS** |
| **Check 5** | `3,185` adversarial mixed-edit alignments verifying BOTH Theorem 1 (`2,972` strict wins) and Theorem 2 (`1,904` strict wins, max gain **`+22`** over Inenaga!) with `0` violations | **PASS** |
| **Check 6** | All 5 necessary equality conditions verified with `0` slack on exact equality instances ($k = 3..8$) | **PASS** |

- **Certificate:** [`certificates/lz77_k_edits_sharp_cert.json`](certificates/lz77_k_edits_sharp_cert.json)
- **SHA-256:** `71c451d4cf58d75ec3e9d1feae986a76b6fc20c8c2277aae43c12876c4447685`

---

## 3. Lean 4.36.0 Formalization (`18/18` Theorems, `0 Classical.choice` — **`800/800` Milestone!**)

Compiled with `lean -DwarningAsError=true contributions/2026-12-02_lz77_k_edits_sharp/lean/LZ77KEditsSharp.lean` (`LEAN_EXIT=0`, `4.07s`, `0 sorry`, `0 warnings`, **`0 Classical.choice`**):
- 15 general structural/algebraic theorems (`slack_decomposed_master_bound`, `equality_forces_zero_slack_conditions`, `trailing_and_last_edit_savings`, `z1_exact_edit_type_bound`, `z2_deletion_invariant_bound`, `prefix_run_break_elimination_telescoping`, `prefix_run_master_bound_beats_inenaga`, `header_concentrated_linear_improvement`, `z3_prefix_run_exact_bounds`, `z3_e3_1_threshold_k6`, `reduced_alphabet_2k_minus_1_inequalities`, `reduced_alphabet_factor_count_identity`, `pure_insertion_parameter_inequalities`, `bivariate_4z_2k_minus_7_identity`, `unary_block_admissible_two_pieces`), PLUS
- 3 **exact in-kernel self-referencing LZ77 parser verifications** via `decide` (`binary_k2_z2_exact_lz77_kernel`, `ternary_k2_z3_exact_lz77_kernel`, `pure_insertion_k2_binary_exact_lz77_kernel` — 0 axioms / `[propext]`-only!).
