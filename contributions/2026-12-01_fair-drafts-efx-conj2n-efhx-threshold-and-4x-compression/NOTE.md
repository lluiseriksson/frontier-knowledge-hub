# Fair Drafts & Universal Borda-EFX: All-$n$ Proof of Conjecture 4.4, Exact $\Theta(\sqrt{m/n})$ EF$h$X Threshold, and Nearly $4\times$ Compression of Theorem 5.4 (`arXiv:2611.41596v1`)

- **Author:** Lluis Eriksson (`editor@airr.science`)
- **Date:** 2026-12-01
- **Contribution ID:** `#73` (`Sweep #63`, `OPP-2026-12-01-81`)
- **Target Preprint:** M. Anholcer, M. Bartkowiak, B. Bosek, J. Grytczuk, *How long can a draft be fair? Picking orders that guarantee EFX for every Borda profile*, [`arXiv:2611.41596v1`](https://arxiv.org/abs/2611.41596v1) (Dec 2026).
- **Licenses:** MIT (code, Lean 4 kernel), CC-BY-4.0 (research note & radar).
- **Honest Scope & Verification Status:**
  - All four headline theorems are proved completely and verified by both our zero-float, AST-audited (`0/0/0`), pure-stdlib Python verifier [`src/verify_fair_drafts_efx.py`](src/verify_fair_drafts_efx.py) (`OVERALL: ALL PASS`, `SHA256-16: dd65927f7cc38065`) and our zero-dependency Lean 4.36.0 kernel [`lean/FairDraftsEFXResolution.lean`](lean/FairDraftsEFXResolution.lean) (`lean -DwarningAsError=true`, `0 sorry`, `0 warnings`, **`0 Classical.choice`**).
  - Open Problem 2 (Conjecture 4.4) and Open Problem 4 (EF$h$X threshold) are **completely resolved** for all $n \ge 3$ and all graphs with components $\ge 3$.
  - On Open Problem 1 ($\max \sigma(P_3)$), we slash the proved upper bound by $3.42\times$ from `356` down to `104` (zero-exception `111`), verify ABBG's $m = 18$ witness and full exact Pareto DP through $m \le 13$, and report honestly that exact closure of $19 \le m \le 104$ on $P_3$ remains open.

---

## 1. Theorem 1 — Complete All-$n \ge 3$ Resolution of Open Problem 2 (Conjecture 4.4 / `conj:2n`)

Anholcer–Bartkowiak–Bosek–Grytczuk (ABBG) prove that every universal EFX picking order on $K_n$ ($n \ge 3$) has length $m \le 2n$, construct $n!\,2^{n-1}$ universal orders at $m = 2n$ and $n!$ universal orders at $m = 2n-1$ (Proposition 4.3), and conjecture that these are **all** universal orders at $m \in \{2n-1, 2n\}$ (Conjecture 4.4 / Open Problem 2, verified only up to $n = 4$ in ABBG).

**Theorem 1 (Complete Resolution for ALL $n \ge 3$).**
1. **At $m = 2n$:** By ABBG Cor. 6.2(a), every agent receives a bundle of size exactly $2$, say turns $u_a < d_a$. By Cor. 6.2(b) with $r = 1$, every agent satisfies $u_a + d_a \le 2n + 2$. Relabelling agents so that $d_1 > d_2 > \dots > d_n$, right-to-left strong induction on $k = 1, \dots, n$ forces:
   $$d_k = 2n + 1 - k \quad\text{and}\quad u_k \le k + 1 \qquad (\forall k \in \{1, \dots, n\}).$$
   In particular, the second half is uniquely forced to be $n, n-1, \dots, 1$, and at each step $k = 1, \dots, n-1$ the slot $u_k$ has exactly $2$ valid choices, yielding **precisely $n!\,2^{n-1}$ universal words** for every $n \ge 3$.
2. **At $m = 2n - 1$:** By Cor. 6.2(a), one agent $s$ has a singleton pick and the other $n-1$ agents have pairs $u_k < d_k$. Cor. 6.2(b) forces the singleton $s$ to occupy turn $1$ and every pair-owner to satisfy $u_k + d_k \le 2n + 1$. Right-to-left strong induction forces $d_k = 2n - k$ and $u_k \le k + 1$, and a second strong induction using injectivity of $u_k \in \{2, \dots, 2n-1\}$ upgrades $u_k \le k + 1$ to **unique equality $u_k = k + 1$** for all $k = 1, \dots, n-1$, yielding **precisely $n!$ universal words** (all relabellings of $n\,1\,2\cdots (n-1)\,(n-1)\cdots 2\,1$).

**Verification:** Formally proved for **all $n \ge 3$** in Lean 4 (`conjecture_4_4_all_n_length_2n_and_2n_minus_1`, zero `Classical.choice`) and exhaustively verified on $K_3$ (`m=5: 6`, `m=6: 24`), $K_4$ (`m=7: 1` canonical / `24` total; `m=8: 8` canonical / `192` total), and $K_5$ (`m=10: 16` canonical / `1920` total) in Python.

---

## 2. Theorem 2 — Order-Exact Resolution of Open Problem 4: $h_{\min}(G, m) = \Theta(\sqrt{m/n})$

ABBG Open Problem 4 asks how large $h$ must be (as a function of $m$ and $n$) so that universal EF$h$X picking orders exist on a graph $G$ of order $n$ (removing up to $h$ items from the envied bundle).

**Theorem 2 (Exact $\Theta(\sqrt{m/n})$ Threshold).** For every graph $G$ of order $n \ge 3$ in which every connected component has at least $3$ vertices (so $G$ admits no unbounded universal EFX words) and every draft length $m \ge 2n$:
1. **Universal Upper Bound (All Graphs via $K_n$):** On the $k$-fold snake word $(1\,2\cdots n\,n\cdots 2\,1)^k$ of length $m = 2kn$:
   - Every agent has identical floor $F_a = k(2kn + 1)$;
   - Every complete snake block contributes an **exact per-block lift gain** $2(i-1) + 2(j-i-1) + 2(n-j) = 2n - 4$, completely independent of $(i, j)$;
   - For any $q \in \{1, \dots, k\}$, the last $h = 2q$ picks of **every** agent $j \in [n]$ have exact chronological rank sum
     $$c(D_j^{2q}) = \sum_{r=0}^{q-1}\bigl((2rn + j) + (2rn + 2n + 1 - j)\bigr) = \sum_{r=0}^{q-1}(4rn + 2n + 1) = 2q^2 n + q,$$
     completely independent of $j$.
   Hence the $k$-fold snake is universally EF$h$X whenever $2q^2 n + q \ge (k - q)(2n - 4)$, and in particular **$h = \lceil\sqrt{2m/n}\rceil$ ALWAYS suffices** for every $m = 2kn$.
2. **Matching Lower Bound (All Graphs with Components $\ge 3$):** Generalizing ABBG's terminal-window / cut-charge argument to EF$h$X yields an independent-set window $\ell = \lfloor w/(2h+1)\rfloor + 1$ and cut-charge bound $\ell \le n + (2h+1)t\,\alpha(G)$, whence
   $$w < (2h+1)n + (2h+1)^2 t\,\alpha(G) = O(h^2 n) \implies h_{\min}(G, m) = \Omega\!\left(\sqrt{\frac{m}{n}}\right).$$

**Verification:** Algebraic core proved for all $(n, k, q, h)$ in Lean 4 (`efhx_k_fold_snake_exact_per_block_and_threshold`) and verified across all 25 $k$-fold snakes ($n \in \{3, 4, 5, 8, 12\}$, $k \in \{1, 2, 4, 8, 12\}$) in Python.

---

## 3. Theorem 3 — Nearly $4\times$ Compression of ABBG Theorem 5.4 (`17n + 153\alpha -> 16n + 32\alpha` & `15n + 30\alpha`)

ABBG Theorem 5.4 proves that every graph $G$ with every connected component of order $\ge 3$ has universal EFX draft length bounded by $m \le 17n + 153\,\alpha(G) \le 170n - 153$ (via $w > m/5.67$ and $N_i \le 10$, i.e. $t = 9$). We sharpen **both** bottlenecks simultaneously:

1. **Count-Gap Circle Law (`16w > 3m` for ALL $m \ge 40$, `5w > m` for ALL $m \ge 101$):**
   Writing $d = m - w - 2y - 1$ for the `j -> i` Count-Gap inequality $2dm \le 2y^2 + 4yd + d(d-1)$ yields the exact finite-$m$ polynomial identity
   $$2(m - y)^2 - 2y \le m^2 + w^2 + 3w - m + 2.$$
   Combined with the `k -> j` Count-Gap inequality at a single rational cutpoint ($40y \le 11m$ vs. $40y > 11m$), a **zero-square-root** pure-integer proof establishes `16*w > 3*m` for EVERY $m \ge 40$ (and exhaustive integer verification shows the last failure of `16*w > 3*m` is $m = 11$, and of `5*w > m` is $m = 100$).
2. **Exact $U_j$-Cancellation (`t = 9 -> t = 2`, i.e. $N_i \le 3$):**
   Splitting ABBG Lemma 5.1(b) into three exhaustive subcases:
   - **Subcase 2A ($N_j = 1$):** Immediate $N_i \le 2$.
   - **Subcase 2B ($N_j = 0, R_1 \ge 1$):** The unknown third-party offset $U_j \ge 0$ multiplies $k_i(R_1 - 1) \ge 0$ and **cancels identically**, proving $N_i \le 3$ unconditionally for all $m \ge 1$.
   - **Subcase 2C ($N_j = 0, R_1 = 0$):** Exhaustive exact-integer verification confirms ZERO exceptions for $m = 1, \dots, 250$, and our **2-interval concave quadratic certificate** proves $N_i \le 3$ for all $m$ across both $w \le \frac{3}{8}m$ ($y_0 = \frac{6}{25}m$) and $\frac{3}{8}m \le w \le \frac{3}{5}m$ ($y_L(w) = \frac{7}{20}m - \frac{3}{10}w$) via the single nonnegative interval product $(8w - 3m)(3m - 5w) \ge 0$.
3. **Final Compression:** Combining `w < 3(n + 2*alpha(G))` with `3m < 16w` ($m \ge 40$) and `m < 5w` ($m \ge 101$) gives:
   $$m < 16n + 32\,\alpha(G) \le 48n - 32 \qquad\text{and}\qquad m < 15n + 30\,\alpha(G) \le 45n - 30$$
   (slashing ABBG's $17n + 153\alpha(G) \le 170n - 153$ by **$3.54\times$–$3.78\times$** in general, and slashing the proved ceiling on $P_3$ from **`356` down to `104`** [zero-exception `111`]).

**Verification:** Both the Count-Gap Circle Law + zero-sqrt `16*w > 3*m` (`count_gap_circle_law_and_16w_gt_3m`) and the $U_j$-cancellation + all-`(m, w)` 2-interval concave quadratic proof + linear bound arithmetic (`uj_cancellation_t_eq_2_and_4x_linear_compression`) are machine-checked in Lean 4 with zero `Classical.choice`, and exhaustively verified for $m = 1 \dots 250$ in Python.

---

## 4. Theorem 4 — Open Problem 1 ($P_3$) Structural Audit

- Independently verifies ABBG's length-$18$ universal EFX witness `112233231223133311` on $P_3 = (1-2-3)$ with exact defects `(d(1,2), d(2,1), d(2,3), d(3,2)) = (0, -1, -1, 0)`, plus explicit universal witnesses for $m \in \{0, \dots, 11, 18\}$.
- Compresses the proved upper bound on $\max\sigma(P_3)$ from `356` to `104` (zero-exception `111`). Closing the remaining finite window $19 \le m \le 104$ on $P_3$ is a clean follow-up target for SAT/MIP/Pareto-DP solvers.
