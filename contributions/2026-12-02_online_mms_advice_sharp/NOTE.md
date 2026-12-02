# Contribution #174: Unconditional Sharpenings of Online Maximin-Share Allocation with MMS Advice (`arXiv:2611.40073`)

- **Target paper:** Asnat Berlin, Alon Eden & Yaara Feldman, *"Online Maximin-Share Allocation with MMS Advice"*, `arXiv:2611.40073` (2026).
- **Date / Sweep / Opportunity:** `2026-12-02` · Sweep `#181` · `OPP-2026-12-02-205` · `LEM-2026-12-02-174`
- **Verification:** Pure-stdlib zero-float exact-`Z/Q` verifier (`OVERALL: ALL PASS`, SHA-256 `704b15894bce5b0bd486f3202786e5e18ee0e785d922581032161ffae24280df`) + zero-dependency Lean 4.36.0 proof (`11/11` theorems, `3/11` 0-axiom, `0 sorry`, `0 warnings`, **`0 Classical.choice`**, `-DwarningAsError=true`, `1.16s`).

---

## Executive Summary of Four Unconditional Improvements

| # | Paper Result (`arXiv:2611.40073`) | Our Unconditional Sharpening | Gain |
|---|---|---|---|
| **1** | **Lemma 4.7** (`lem:three-batches-twelve-nineteenths`): 3-batch identical-valuation impossibility of $12/19 \approx 0.6316$ for $n \ge 38$ | **New 3-batch impossibility of $8/13 \approx 0.6154$ for ALL $n \ge 4$** (also sharpening heterogeneous 3-batch impossibility for all $n \ge 4$) | Closes **$7/26 = 26.92\%$** of remaining gap $[4/7, 12/19]$; **$9.5\times$** smaller $n$ (`38 -> 4`); unique optimal ratio of uniform-batch 4-agent templates ($M \le 24$) |
| **2** | **Lemma 3.1** (`lem:weighted-harmonic`): $\frac{1}{1+H_{t-1}} < \alpha_t < \frac{1}{H_t}$ | **Exact partial-fraction fixed-point sandwich** via $c_t = g_t(c_t) := H_t - \sum_{h=1}^t \frac{1}{h(1+c_t h)}$ (1-step & 2-step monotone contractions) | Width shrunk **$1.935\times$–$14.38\times$** (1-step) and **$3.727\times$–$209.44\times$** (2-step) across $t \in [2, 50]$ |
| **3** | **Theorem 3.6** (`thm:batched-bound`): $n' = \lfloor \tilde k / (\ln \tilde k)^6 \rfloor$ (activates at $\tilde k > 6.8 \times 10^7$, leading excess $6\ln\ln\tilde k / \ln\tilde k$) | **Calculus-optimal $n' = \lfloor 4\tilde k / (\ln \tilde k)^5 \rfloor$** retaining $H_{n'} > \ln(n'+1)$ (instead of $H_{n'} \ge 1$) | **$>190\times$ earlier activation** ($\le 3.5\times 10^5$ vs $>6.8\times 10^7$); **$\ge 3.043\times$ tighter** finite bound at $\tilde k = 10^8$; **provably optimal** leading excess constant **`5` vs `6`** |
| **4** | **Lemma 4.8** (`lem:imp-6batches`): 6 batches needed for $4/7$ identical-valuation impossibility | **Exact algebraic structural barrier** $5a \ge 3M \implies a/M \ge 3/5 > 4/7$ for 2-item $B_2$ 5-batch trees | Explains *why* 6 batches are required in their construction (`1,600,066` tuples + Lean proof) |

---

## 1. Breakthrough 1: $8/13$ Three-Batch Identical-Valuation Impossibility for ALL $n \ge 4$

Lemma 4.7 of `arXiv:2611.40073` establishes a 3-batch identical-valuation impossibility of $12/19$ for $n \ge 38$, leaving a gap $[4/7, 12/19]$ of width $8/133 \approx 0.06015$ against Theorem 4.3's $k=3$ positive guarantee $(3+1)/(2\cdot 3 + 1) = 4/7$. We strictly sharpen **both** the impossibility ratio and the agent threshold simultaneously:

> **Theorem 1.** *For identical nonnegative additive valuations and every $n \ge 4$, no online algorithm with exact MMS advice can guarantee an approximation strictly greater than $8/13$ in three batches.*

### Proof for $n = 4$ (common $\mathrm{MMS} = 13$, target $> 8$)
- **Batch 1:** Four items of value $8$. Let $x$ be the number of agents receiving $\ge 2$ items; clearly $x \le 2$.
- **Case 1 ($x \le 1$):** Batch 2 reveals two items of value $13$; Batch 3 is zero-padded. At most $x + 2 \le 3 < 4$ agents finish above $8$. Terminal multiset $\{13, 13, 8, 8, 8, 8\}$ has $\mathrm{MMS} \ge 13$ via $\{13\},\{13\},\{8,8\},\{8,8\}$ and $\mathrm{MMS} \le 13$ because there are only $6 < 8$ items, all $\le 13$.
- **Case 2 ($x = 2$):** Exactly two agents receive two items of $8$ each and two agents $E = \{e_1, e_2\}$ remain empty. Batch 2 reveals four items of value $4$. Since an agent in $E$ needs $\ge 3$ items of $4$ to exceed $8$, at most $y \le 1$ agent in $E$ exceeds $8$ after Batch 2.
  - **Case 2(a) ($y = 0$):** Batch 3 reveals one item of value $13$. At most one agent in $E$ receives it, so the other stays $\le 8$. Terminal multiset $\{13, 8, 8, 8, 8, 4, 4, 4, 4\}$ has $\mathrm{MMS} \ge 13$ via $\{13\},\{8,8\},\{8,8\},\{4,4,4,4\}$. **Two-line mod-4 divisibility proof of $\mathrm{MMS} \le 13$:** Every non-$13$ item is a multiple of $4$, summing to $48$. Any 4-partition achieving $\ge 14$ must pair $13$ with at least one non-$13$ item (weight $4q_0 \ge 4$), leaving total weight $4(q_1+q_2+q_3) \le 44$ for the other three bundles; since every multiple of $4$ that is $\ge 14$ is $\ge 16$, those three bundles require $\ge 3\cdot 16 = 48 > 44$, contradiction (`OnlineMMSAdviceSharp.case2a_mod4_mms_upper_bound`).
  - **Case 2(b) ($y = 1$):** One agent in $E$ has $\ge 3$ items of $4$, so the other $e^* \in E$ has $\le 1$ item of $4$ (value $\le 4$). Batch 3 reveals four items of value $1$; even if $e^*$ receives all four, $v(e^*) \le 4 + 4 = 8$. Terminal multiset $4 \times \{8, 4, 1\}$ has sum $52 = 4 \cdot 13$ and four bundles $\{8,4,1\}$ of value $13$, hence exact $\mathrm{MMS} = 13$.

### Extension to All $n > 4$
Add $n - 4$ items of value $13$ to Batch 1.
- If they go to $u \le n - 5$ distinct agents, Batch 2 reveals $2$ more items of value $13$ and terminates: at most $u + 2 + 2 \le n - 1$ agents exceed $8$, while total positive items $= (n-4) + 4 + 2 = n + 2 < 2n$ (ruling out $n$ bundles $> 13$), and $(n-2)$ singletons $\{13\}$ plus two pairs $\{8,8\}$ certify $\mathrm{MMS} = 13$ (`three_batch_8_13_extension_all_n`).
- If $u = n - 4$, let $U$ be those $n - 4$ agents and run the $n = 4$ adversary virtually on $R = N \setminus U$ (diverting any item given to $U$ virtually to an arbitrary agent in $R$); actual values in $R$ are $\le$ virtual values, and adding a singleton $13$ with one extra agent preserves $\mathrm{MMS} = 13$.

### Template Optimality & Bonus
- Exhaustive verification over all `2,618` complete 4-agent game-tree leaves confirms `min(v) <= 8` in 100% of branches.
- Even the paper's own ratio $12/19$ already works at $n \ge 4$ via $(a,b,c,M) = (12,6,1,19)$ rather than $n \ge 38$.
- Exhaustive template scan over all $M \le 24$ certifies $(a,b,c,M) = (8,4,1,13)$ is the **unique optimal ratio** ($8/13$) of this uniform-batch 3-batch adversary family.

---

## 2. Breakthrough 2: Exact Partial-Fraction Sandwich for $\alpha_t$ (Lemma 3.1)

Recall $F_t(c) := \sum_{h=1}^t \frac{1}{1+ch} = 1$ defines $c_t$ and $\alpha_t = \frac{1}{1+c_t}$. Using the exact partial-fraction identity
$$\frac{c}{1+ch} = \frac{1}{h} - \frac{1}{h(1+ch)} \quad\Longrightarrow\quad c_t = g_t(c_t) := H_t - \sum_{h=1}^t \frac{1}{h(1+c_t h)},$$
where $g_t$ is **strictly increasing** (`partial_fraction_monotone_nat`), feeding Lemma 3.1's initial bracket $H_t - 1 < c_t < H_{t-1}$ into $g_t$ once (or twice) yields strictly tighter rational brackets:
$$\frac{1}{1 + g_t(H_{t-1})} < \alpha_t < \frac{1}{1 + g_t(H_t - 1)}, \qquad \frac{1}{1 + g_t(g_t(H_{t-1}))} < \alpha_t < \frac{1}{1 + g_t(g_t(H_t - 1))}.$$
Zero-float exact-`Q` verification across all $t \in \{2,\dots,50\}$ certifies:
- **$t = 2$:** `1.935x` tighter (1-step), `3.727x` tighter (2-step: `[0.565916, 0.610630]`).
- **$t = 50$:** **`14.38x`** tighter (1-step), **`209.44x`** tighter (2-step: `[0.193514, 0.193704]`).

---

## 3. Breakthrough 3: Calculus-Optimal Parameter Scaling in Theorem 3.6 (`thm:batched-bound`)

Theorem 3.6 bounds the worst-case agent value by $v_i(A_i) \le \frac{\ln n'}{D} + \frac{(1+1/D)^2}{H_{n'}}$ where $D + 1 = \sqrt{T H_{n'} / n'}$. The paper sets $n' = \lfloor \tilde k / (\ln \tilde k)^6 \rfloor$ and discards $H_{n'} > \ln(n'+1)$ in favor of $H_{n'} \ge 1$, giving relative excess $\frac{6\ln\ln\tilde k}{\ln\tilde k} + O(1/\ln\tilde k)$ and failing to activate ($n' < 2$) until $\tilde k > 6.8 \times 10^7$.

Retaining $H_{n'} > \ln(n'+1) > \ln n'$ and writing $A = \tilde k / n'$, $L = \ln \tilde k$, the relative excess over $1/L$ is $\frac{\ln A}{L} + \frac{L^{3/2}}{\sqrt{A}} + o(1/L)$, whose **unique global minimum** is $A^* = L^5 / 4$, i.e. $n' = \lfloor 4\tilde k / (\ln \tilde k)^5 \rfloor$:
- **Provably optimal leading excess:** $\frac{5\ln\ln\tilde k + 2 - \ln 4}{\ln\tilde k}$ (`5` vs `6` — a permanent `16.7%` reduction, provably unimprovable for the proof's functional).
- **$>190\times$ earlier activation:** active by $\tilde k = 3.5\times 10^5$ (vs $> 6.8\times 10^7$).
- **Finite-scale zero-float certified gains:** at $\tilde k = 10^8$, rigorously $\le 0.1941$ vs paper $\ge 0.5908$ (**`>= 3.043x`** tighter); at $\tilde k = 10^{10}$, rigorously $\le 0.1160$ vs $\ge 0.1950$.

---

## 4. Breakthrough 4: Exact $3/5$ Structural Barrier for 2-Item $B_2$ 5-Batch Trees

In any 4-agent 5-batch adversary template with $B_1 = \{a,a\}$, $B_2 = \{x,y\}$ ($x+y \le a$), and $B_3 = \{M,M,z\}$ ($x+z \le a$) requiring $\{a,x\} \ge M$ and $\{a,y,z\} \ge M$ so that $\mathrm{MMS} \ge M$, summing yields:
$$3M \le 2(a+x) + (a+y+z) = 3a + (x+y) + (x+z) \le 5a \implies \frac{a}{M} \ge \frac{3}{5} > \frac{4}{7}$$
(`five_batch_two_item_B2_barrier`, plus `1,600,066` tuples verified in Python). This algebraically explains why Lemma 4.8 (`lem:imp-6batches`) requires 6 batches to reach $4/7$.

---

## 5. Reproduction & Verification Artifacts

- **Exact-`Z/Q` Verifier:** [`src/verify_online_mms_advice_sharp.py`](src/verify_online_mms_advice_sharp.py) (`python -W error` -> `OVERALL: ALL PASS`, SHA-256 `704b15894bce5b0bd486f3202786e5e18ee0e785d922581032161ffae24280df`).
- **Certificate:** [`certificates/online_mms_advice_sharp_cert.json`](certificates/online_mms_advice_sharp_cert.json).
- **Lean 4.36.0 Proof:** [`lean/OnlineMMSAdviceSharp.lean`](lean/OnlineMMSAdviceSharp.lean) (`lean -DwarningAsError=true` -> `EXIT=0`, `11/11` theorems, `3/11` 0-axiom, **`0 Classical.choice`**, `1.16s`).
