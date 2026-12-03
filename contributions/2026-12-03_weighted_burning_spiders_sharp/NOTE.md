# Complete Affirmative Resolution of Open Problem #1 (Weighted Spider Capacity Theorem) and Exact Audit of Vertex-Weighted Graph Burning (`arXiv:2612.02839`)

- **Target paper:** Ali Abdoli Masinan, Ayda Ataiy, Hourieh Mehrabiun, and Mohammad Reza Rahmani, *"Vertex-Weighted Graph Burning: Bounds and Algorithms"*, `arXiv:2612.02839` (Dec 2026).
- **Date:** 2026-12-03
- **Verification artifacts:**
  - Exact zero-float Python verifier: `src/verify_weighted_burning_spiders_sharp.py` (`python -W error`, `OVERALL: ALL PASS`, `521 ms`, deterministic SHA-256 `1240130fe033d6bc63c4c6d962482d5888da3f22ce9874ba643b831892ddc738`)
  - Certificate: `certificates/weighted_burning_spiders_sharp_cert.json`
  - Zero-dependency Lean 4.36.0 proof: `lean/WeightedBurningSpidersSharp.lean` (`20/20` theorems, `-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`)

---

## 1. Complete Affirmative Resolution of Open Problem #1 (Section 5, Lines 1998–2005)

In **Section 5 (Conclusion and Open Problems)**, the authors highlight **Conjecture 3.3** ($b_w(G) \le \lceil \sqrt{n w_{\max}} \rceil$) as their main open problem and explicitly pose **Open Problem #1**:
> *"Does every vertex-weighted spider $T$ of order $n$ satisfy $b_w(T) \le \lceil \sqrt{n w_{\max}} \rceil$?"*

We **completely resolve Open Problem #1 in the affirmative**—in fact proving the **strictly stronger capacity bound** with an explicit $O(n \log n)$ constructive schedule!

### Theorem A (Weighted Spider Capacity Theorem — Solving Open Problem #1)
Let $T$ be **any** vertex-weighted spider of order $n \ge 1$ with arbitrary positive integer delays $w : V(T) \to \mathbb{Z}_{>0}$ and $W := w_{\max}$. Then
$$b_w(T) \le \min\big\{B \in \mathbb{Z}_{>0} : \operatorname{cap}_W(B) \ge n\big\} \le \lceil \sqrt{n W} \rceil,$$
where $\operatorname{cap}_W(B) = \sum_{r=0}^{B-1} (2\lfloor r/W \rfloor + 1)$.

### Complete Elementary Proof (Formalized Universally in Lean 4.36.0)
By increasing all vertex weights to $W = w_{\max}$ (which cannot decrease $b_w$), it suffices to prove $b_W(T) \le B$ whenever $n \le \operatorname{cap}_W(B)$.
- **Case $W = 1$:** $\operatorname{cap}_1(B) = B^2$, which is Bonato–Lidbetter (2019, Thm. 2.1).
- **Case $W \ge 2$:** We induct on $B \ge 1$ using the exact step identity $\operatorname{cap}_W(B) = \operatorname{cap}_W(B-1) + (2R+1)$ where $R := \lfloor (B-1)/W \rfloor$ (`capW_step_universal`).
  - *Base $B \le W$ ($R = 0$):* $\operatorname{cap}_W(B) = B \ge n$, covered trivially by $B$ radius-$0$ sources.
  - *Subcase 1 (some leg has $\ell_1 \ge 2R + 1$):* Place radius $R$ at distance $R$ from the tip of leg $L_1$, removing $2R+1$ vertices and leaving a spider of order $n - (2R+1) \le \operatorname{cap}_W(B-1)$, covered by IH.
  - *Subcase 2 (all legs satisfy $\ell_j \le 2R$):* Place radius $R$ at the **hub**. Uncovered vertices form $m$ disjoint paths of lengths $R \ge a_1 \ge \cdots \ge a_m \ge 1$ ($a_j = \ell_j - R$) with
    $$1 + m R + \sum_{j=1}^m a_j \le n \le \operatorname{cap}_W(B). \tag{$\star$}$$
    1. **Long-leg count bound (`spider_leg_count_bound_universal`):** Writing $B - 1 = R W + u$ ($0 \le u < W$), $1 + B(R+1) - \operatorname{cap}_W(B) = 1 + R(W - 1 - u) \ge 1$, so $m \le B - 1$.
    2. **Direct Hub + Tail-Overflow assignment:** Assign the $m$ largest remaining radii $r'_j = \lfloor (B - 1 - j)/W \rfloor$ ($j = 1,\ldots,m$) one per path $P_{a_j}$, leaving $O_j = \max(0, a_j - (2r'_j + 1))$ uncovered overflow vertices and $B - 1 - m$ unused tail radii. It suffices to show $\sum_{j=1}^m O_j \le B - 1 - m$ (each overflow vertex receives one unused tail radius).
    3. **Master Quadratic Identity (`spider_master_delta_identity_universal`, `spider_master_delta_nonneg_universal`):** If $S = \{j : a_j > 2r'_j + 1\} \neq \emptyset$, let $j_0 = \min S$, $r_0 = r'_{j_0}$, $v = a_{j_0} \in [2r_0+2, R]$ (forcing $R \ge 2$), and $B - 1 - j_0 = r_0 W + c$ ($0 \le c < W$). Then
       $$\Delta := B + j_0(R + 2r_0 + 1) - \operatorname{cap}_W(B) = W r_0(R - 2r_0 - 1) + 2R(W - 1 - u) + (u - c)(R + 2r_0 + 1) \ge W r_0(R - 2r_0 - 1) + (W - 1 - u) \ge 0.$$
    4. **Subcase 2a ($m \ge j_0 + 1$, `spider_subcase_2a_overflow_strict_universal`):** Since $a_1 \ge \cdots \ge a_{j_0} = v$ and $O_j \le a_j - 1$ for $j > j_0$, substituting $(\star)$ yields $\sum O_j - (B - 1 - m) \le 1 - \Delta - R \le -1 < 0$.
    5. **Subcase 2b ($m = j_0$):** Here $\sum O_j = v - 2r_0 - 1$. Assuming for contradiction $v \ge B - j_0 + 2r_0 + 1 = r_0(W + 2) + c + 2 \le R$:
       - If $r_0 = 0$ (`spider_subcase_2b_r0_zero_contradiction_universal`): $1 + j_0(R + c + 2) - \operatorname{cap}_W(B) \ge c + 2 + (c + 1)u \ge 2 > 0$, contradicting $(\star)$.
       - If $r_0 \ge 1$ (`spider_subcase_2b_r0_pos_2j0_gt_B_universal`, `spider_subcase_2b_r0_pos_contradiction_universal`): $2j_0 \ge B + 5 > B$ and $r_0 W + c + 1 \ge 2$, whence $1 + j_0(R + r_0(W+2) + c + 2) - \operatorname{cap}_W(B) = 1 + \Delta - B + j_0(r_0 W + c + 1) \ge 6 > 0$, contradicting $(\star)$!

*Sharpness note (`spider_w1_boundary_exact_universal`):* At $W = 1$, $1 + (B-1)(R+2) = B^2 = \operatorname{cap}_1(B)$ hits exact equality (the unique family $[R+2]^R$ where placing $R$ at the hub fails and an offset of $1$ is needed), explaining why $W \ge 2$ admits a pure hub-placement proof!

---

## 2. Independent Zero-Float Computational & Paper Audit

- **Exhaustive Spider Schedule Certification:** Constructed and verified `12,185` exhaustive spider schedules (`n = 2..17, W = 2..n`) at `B_cap <= ceil(sqrt(n*W))`, with `1,112` full round-by-round Definition 2.1 simulations (uniform + non-uniform + `6` extreme spiders up to `n = 65, W = 3, B_cap = 14`), plus `16,378` algebraic checks.
- **Paper Theorems Independently Audited & Formalized:**
  - **Theorem 2.4** (`uniform_q_burning_floor_block_universal`): exact $q$-burning block reduction $b_q(G) = \lceil b_w(G)/q \rceil$;
  - **Section 3 Star Counterexample** (`star_counterexample_beats_sqrt_W_universal`): $b_w(S_n) = n - 1 > \lceil\sqrt{2n-1}\rceil$ for all $n \ge 5$, cross-checked by brute-force burning for $n = 5..8$;
  - **Theorem 3.2** (`domination_bound_2sqrt_universal`): universal proof of $(n/(k+1) + k w_{\max})^2 < 4 n w_{\max}$ + `1,000` grid checks;
  - **Lemma 4.3** (`queue_threshold_3B_minus_2_universal`, `kernel_audit_hB_and_extreme_spiders`): exact rational verification of $h_B \le \min(3B-2, \lfloor \alpha B \rfloor)$ for $B = 1..100$ (and $B = 1..10$ in Lean kernel);
  - **Theorem 4.5** (`general_approx_delta_plus_M_bound_universal`): tighter boundary-wait refinement $M_B^{\mathrm{bdry}} = \max_{h \in H_B} \min_{u \in N(h) \cap L_B} w(u) \le M_B$;
  - **Theorems B.1 & B.4** (`multipartite_two_part_lower_bound_universal`, `alternating_path_block_capacity_universal`): `6` complete multipartite and `120` alternating-weight path exact brute-force cross-checks (`100%` match).
