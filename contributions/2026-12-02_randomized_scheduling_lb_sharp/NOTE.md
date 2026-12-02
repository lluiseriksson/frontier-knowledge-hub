# Contribution #176: Fractional-Ratio Odd-$m$ Two-Batch Construction for Randomized Online Scheduling (`arXiv:2611.38209`, Extending Sweep #183)

- **Target preprint:** Jianan Lin, *"An Improved Lower Bound for Randomized Online Scheduling"*, `arXiv:2611.38209` (`cs.DS`, 2026).
- **Relation to Sweep #183 (`b93e287`):** Sweep #183 proved that Lin's original integer-ratio (`2u_r`) construction beats $\sigma_m$ for all even $m \ge 4$ and all odd $m \ge 31$, and breaks $\frac{e}{e-1}$ for all even $m \ge 294$ and all odd $m \ge 365$ (all $m \ge 364$), while noting that Lin's formula fails to beat $\sigma_m$ on all odd $m \in \{5, 7, \dots, 29\}$. This contribution introduces a **new fractional-ratio odd-$m$ two-batch construction** ($W_r = \frac{m}{h}u_r = (2 + \frac{1}{h})u_r$) that strictly dominates Lin's odd-$m$ bound for **every** odd $m \ge 5$, **halves** the odd-$m$ threshold to beat $\sigma_m$ (**$m \ge 15$ vs $m \ge 31$**, universal **$m \ge 14$**), and cuts the universal threshold to break $\frac{e}{e-1}$ from **$m \ge 364$ down to $m \ge 338$** (odd **$m \ge 339$ vs $365$**).
- **Date / Sweep / Opportunity:** `2026-12-02` · Sweep `#185` · `OPP-2026-12-02-209` · `LEM-2026-12-02-176`
- **Verification:** Pure-stdlib zero-float exact-`Z/Q` verifier (`OVERALL: ALL PASS`, SHA-256 `26ee2f21076cd60b8294ebd93626f176e968f37a5f76793ea84b34ba223007c5`) + zero-dependency Lean 4.36.0 proof (`10/10` theorems, `2/10` 0-axiom, `0 sorry`, `0 warnings`, **`0 Classical.choice`**, `-DwarningAsError=true`, `1.78s`).

---

## Summary of New Odd-$m$ Sharpenings Beyond Sweep #183

| Benchmark | Lin (`arXiv:2611.38209`) | Sweep #183 (`b93e287`, Lin's `2u_r`) | **This Contribution (`W_r = (m/h)u_r`)** |
|---|---|---|---|
| **Beats $\sigma_m$ on odd $m$** | $m \ge 10^8$ | Odd $m \ge 31$ (fails all odd $m \le 29$) | **Odd $m \ge 15$** (halved! Closes `{15,17,19,21,23,25,27,29}`) |
| **Universal $R_m^* > \sigma_m$** | $m \ge 10^8$ | All $m \ge 30$ | **All $m \ge 14$** (and all even $m \ge 4$) |
| **Breaks $\frac{e}{e-1}$ on odd $m$** | $m \ge 10^8$ | Odd $m \ge 365$ (all $m \ge 364$) | **Odd $m \ge 339$** (**all $m \ge 338$**, `>294,000x` below $10^8$) |
| **Pointwise odd-$m$ bound** | $\Phi_m^{\text{Lin}}$ | $\Phi_m^{\text{Lin}}$ | **Strictly higher on ALL `49/49` odd $m \in [5, 101]$** |

---

## 1. The New Fractional-Ratio Odd-$m$ Construction ($m = 2h + 1$)

Why does Lin's original construction lag badly on odd $m = 2h + 1$? Setting $h = \lfloor m/2 \rfloor$ and $k_r = m - h + r = h + 1 + r$ leaves only $h - r$ machines in $J_r$ (making $u_r = \frac{m}{h-r}$ overly large), while in $J'_r$ the $m - h = h + 1$ non-Batch-2 machines have capacity $2(h+1)u_r$, leaving $(h + 1 - r)u_r > (h - r)u_r = m$ — wasting a full extra $u_r$ of offline capacity.

We eliminate this waste completely for every odd $m = 2h + 1$ ($h \ge 1$) and $1 \le r \le h$:
- **Batch 1 ($J_r$):** $k_r = h + r$ jobs of size $u_r = \frac{m}{h + 1 - r}$. The remaining $m - k_r = h + 1 - r$ machines pack the prefix of total size $m$ exactly, so $\operatorname{OPT}(J_r) = u_r$.
- **Batch 2 ($J'_r$):** $h + 1$ jobs of fractional-ratio size $W_r = \frac{m}{h} u_r = \left(2 + \frac{1}{h}\right) u_r$. Placing these $h + 1$ jobs on $h + 1$ machines and packing the $h + r$ Batch-1 jobs onto the remaining $h$ machines (at most 2 per machine since $r \le h$) leaves total capacity
  $$h W_r - (h + r) u_r = (2h + 1 - h - r) u_r = (h + 1 - r) u_r = m$$
  (`odd_two_batch_overlap_and_capacity`), so $\operatorname{OPT}(J'_r) = W_r$!
- **Flat-Block Packing (`odd_flat_block_packing_bound`):** In $J_r$, $h + 1 - r$ machines are non-full ($m - (h + 1 - r) = h + r \ge h + 1 \ge D$); in $J'_r$, $h$ machines are non-full ($m - h = h + 1 \ge D$). Thus any flat block of $D \le h + 1$ equal-size jobs of size $A$ packs into both $J_r$ and $J'_r$.
- **Sharp Disjoint-Block Load Inequality (`odd_load_pair_le_u`):** Since $\{r, \dots, h + r - 1\}$ ($h$ machines with load $\ge \ell_r$) and $\{h + r, \dots, 2h + 1\}$ ($h + 2 - r$ machines with load $\ge \ell_{h+r}$) are disjoint subsets of $[2h + 1]$,
  $$h\ell_r + (h + 2 - r)\ell_{h+r} \le m = (h + 1 - r) u_r \implies \ell_r + \ell_{h+r} \le u_r$$
  for ALL $1 \le r \le h$ (strictly sharper than Lin's $\ell_r + \ell_{h+r} < 2u_r$, and essential for Case 1 when $W_r \le 3u_r$!).
- **Makespan Sum (`odd_two_batch_makespan_sum`):** Because overlap is $k_r + (h + 1) - m = r$ (`odd_two_batch_overlap_and_capacity`) and $W_r \le 3u_r$ for all $h \ge 1$, all 5 exhaustive assignment cases yield
  $$C(J_r) + C(J'_r) \ge \left(2 + \frac{m}{h}\right) u_r + \ell_r + \ell_{h+r},$$
  giving for every odd $m = 2h + 1$ and $1 \le K \le h$, $K \le D \le h + 1$:
  $$R_m^* \ge \Phi_m^{\mathrm{odd}}(K, D) := \frac{1 + \left(2 + \frac{m}{h}\right) H_m^{\mathrm{odd}}}{Q_m + \left(1 + \frac{m}{h}\right) H_m^{\mathrm{odd}}}, \qquad H_m^{\mathrm{odd}} := \sum_{r=1}^K \frac{1}{h + 1 - r}.$$

---

## 2. Independent Verification & Lean 4.36.0 Formalization

- **Exact-`Z/Q` Verifier:** [`src/verify_randomized_scheduling_lb_sharp.py`](src/verify_randomized_scheduling_lb_sharp.py) (`python -W error` -> `OVERALL: ALL PASS`, SHA-256 `26ee2f21076cd60b8294ebd93626f176e968f37a5f76793ea84b34ba223007c5`): certifies strict dominance over Lin's odd-$m$ bound on all `49/49` odd $m \in [5, 101]$, $R_m^* > \sigma_m$ for all odd $m \ge 15$ (all $m \ge 14$), $R_m^* > \frac{e}{e-1}$ for all odd $m \ge 339$ (all $m \ge 338$), plus independent signed-cancellation certificate (`92.3x` tighter error constant `0.5845/m` vs `54/m`, `Phi0 > e/(e-1) + 13999/10^7`).
- **Certificate:** [`certificates/randomized_scheduling_lb_sharp_cert.json`](certificates/randomized_scheduling_lb_sharp_cert.json).
- **Lean 4.36.0 Proof:** [`lean/RandomizedSchedulingLBSharp.lean`](lean/RandomizedSchedulingLBSharp.lean) (`lean -DwarningAsError=true` -> `EXIT=0`, `10/10` theorems, `2/10` 0-axiom, **`0 Classical.choice`**, `1.78s`).
