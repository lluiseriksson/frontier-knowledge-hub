# Contribution #28: Method-of-Moments Impossibility Barrier, Forensic Stirling-Drop Repair, and Explicit Dual-BCH / Dual-Golay Bounds for Derandomized Sunflowers (`arXiv:2611.23109v1`, Question 1)

- **Author:** Lluis Eriksson (`editor@airr.science`)
- **Date:** 2026-11-30 (Sweep #22, `OPP-2026-11-30-36`, advancing `OPP-2026-11-29-07` Q1)
- **Target Paper:** Bruno Pasqualotto Cavalar, Gabriel Fabris, Partha Mukhopadhyay, Srikanth Srinivasan, Amir Yehudayoff, *Derandomized Sunflowers and Radical Lower Bounds*, `arXiv:2611.23109v1` (2026), §3 (Theorem 3.1 / `thm:robust-sunflower-pseudo`) and §6 Question 1 (`kolinhuang0427/open-math-results/targets/cavalar-2611.23109-derand-sunflowers`).
- **Hub Cross-Link:** `lluiseriksson/sunflower-base-certificates` (base-certificate framework for $r$-spread families).
- **License:** CC-BY-4.0 (this note); MIT (`src/verify_derand_sunflower_barriers.py`, `lean/DerandSunflowerBarriers.lean`).

---

## Executive Summary

Cavalar–Fabris–Mukhopadhyay–Srinivasan–Yehudayoff (`arXiv:2611.23109v1`) prove a derandomized robust sunflower lemma for $(\varepsilon, t)$-pseudo-independent distributions: an $r$-spread $w$-DNF $\mathcal{F}$ with $r = \Omega(\frac{w}{q}\log(1/\delta))$ satisfies $\Pr_{\mathcal{D}}[\mathcal{F}(x) = 0] \le \delta$ whenever $t = \Omega(w\log(1/\delta))$ and $\varepsilon = O(1/w)$ (Theorem 3.1). Their **Open Question 1** asks whether the linear dependence on $w$ can be improved to the fully-independent Alweiss–Lovett–Wu–Zhang (ALWZ) regime $r = O(\frac{1}{q}\log(w/\delta))$ under $t$-wise independence.

We establish **four exact, machine-verified results** (certified in zero-dependency Lean 4.36.0 with `0 sorry`, `0 warnings`, `0 Classical.choice`, and pure-$\mathbb{Q}$ zero-float stdlib Python `OVERALL: ALL PASS`, SHA-256 `d7bdf21a3feeb516`):

1. **Exact Method-of-Moments Impossibility Barrier (Theorem 1 — even at $t = \infty$!):** On the canonical $r$-spread $w$-DNF $K_{r,\dots,r}^{(w)} = \bigwedge_{a=1}^w \bigvee_{b=1}^r x_{a,b}$ ($N = r^w$ terms, empty core), the centered term-sum $Y = \sum_{T \in \mathcal{F}} \prod_{v \in T} x_v$ has **exact** relative variance
   $$\frac{\operatorname{Var}(Y)}{\mu^2} = \left(1 + \frac{1-q}{qr}\right)^w - 1,$$
   and hence by Jensen's inequality $\frac{\mathbb{E}[(Y-\mu)^p]}{\mu^p} \ge \left(\left(1 + \frac{1-q}{qr}\right)^w - 1\right)^{p/2}$ for **every** even integer $p \ge 2$. Therefore, **no** refinement of the Cavalar et al. $p$-th central-moment method on $Y$ can ever yield a nontrivial ($< 1$) upper bound unless
   $$r > \frac{1-q}{q(2^{1/w} - 1)} \ge \frac{1-q}{q} w \qquad \left(\text{asymptotically } r > \frac{1-q}{\ln 2}\cdot \frac{w}{q}\right).$$
   In particular, reaching Question 1's ALWZ regime $r = O(\frac{1}{q}\log(w/\delta))$ **provably requires leaving the method-of-moments framework on $Y$ altogether** (even under full product independence $t = \infty$!).

2. **Forensic Identification & Exact Multinomial–Cayley Repair of a Stirling-Drop Bug in Theorem 3.1 (`writeup.tex` L1090 & L1128, Theorem 2):** In `writeup.tex`, the proof of `lem:piconsistentpseudo` (L1090) prematurely bounds $a_j \le p$ before summing over set partitions $\pi$ of $[p]$, and then L1128 (`eq:Xpbound1`) **silently drops the entire Stirling partition count** $S_{c_1}(p, m)$ (missing e.g. $(p-1)!! = 105$ at $p=8, m=4, c_1=0$, which if restored after L1090 would square $p^{p-m}$ to $p^{2(p-m)}$ and destroy the $rq/w$ exponent!). We prove the **Multinomial–Cayley Cancellation Identity**, keeping $\prod_{j > c_1} a_j^{a_j - 1}$ intact against $\frac{p!}{c_1!\,k!\,\prod a_j!}$ via the elementary absorption $a^a \le 4^a a!$ (`cayley_factorial_absorption`), $p! \le m!\,p^{p-m}$ (`fact_le_fact_mul_pow`), and the **$2\times$-sharper singleton floor** $c_1 \ge 2m - p$ (`exact_singleton_floor_sharp`, sharpening Cavalar's L1120 $c_1 \ge m - p/2$), cleanly restoring $\exp(-\Omega(\min\{t/w, rq/w\}))$ with explicit constants.

3. **Explicit $t$-Wise Independence Lower Bounds via Dual-BCH & Dual-Golay Codes (Theorem 3):** Assigning $w$ independent copies of a binary $2k$-wise independent linear code $\mathcal{C} \subseteq \{0, 1\}^r$ (dual of a $k$-error-correcting code) to the $w$ blocks of $K_{r,\dots,r}^{(w)}$ gives an **exact** $2k$-wise independent distribution on $\{0, 1\}^{rw}$ with marginal $q = 1/2$ and
   $$\Pr[K_{r,\dots,r}^{(w)}(x) = 0] = 1 - (1 - |\mathcal{C}|^{-1})^w.$$
   - Using primitive dual-BCH codes ($|\mathcal{C}| \le (r+1)^k$ for $r = 2^m - 1$), achieving failure probability $\le \delta$ forces
     $$r \ge \left(\frac{w}{\delta}\right)^{1/\lfloor t/2 \rfloor} - 1 \qquad (\text{e.g. } r = \Omega(w/\delta) \text{ at } t=2,\ r = \Omega(\sqrt{w/\delta}) \text{ at } t=4).$$
   - Consequently, **any** $t$-wise independent robust sunflower lemma achieving Question 1's $r = O(\log(w/\delta))$ strictly requires
     $$t = \Omega\!\left(\frac{\log(w/\delta)}{\log\log(w/\delta)}\right).$$
   - We explicitly construct and exhaustively certify: Hadamard codes ($t=2$, $r \in \{3, 7, 15\}$), the dual 2-error-correcting binary BCH $[15, 8]$ code ($t=4$, $256$ codewords, all $\binom{15}{4} = 1{,}365$ $4$-tuples checked), and the dual of the perfect binary Golay $[23, 12, 7]$ code, i.e., $[23, 11, 8]$ ($t=6$, $2{,}048$ codewords, primal minimum distance $d = 7$).

4. **Pure-$\mathbb{Q}$ Krawtchouk Dual-LP Upper Bound & Exact Hadamard/Golay Tightness (Theorem 4):** Using the rational degree-$k$ polynomial $P_k(x) = \sum_{|S| \le k} \prod_{i \in S} \frac{q - x_i}{1 - q}$ (no square roots!), we prove that for **every** $2k$-wise independent distribution $\mathcal{D}$ on $\{0, 1\}^r$ with marginal $q \in (0, 1)$,
   $$\Pr_{\mathcal{D}}[x = 0^r] \le \left(\sum_{j=0}^k \binom{r}{j}\left(\frac{q}{1-q}\right)^j\right)^{-1}.$$
   At $q = 1/2$, this upper bound is **attained with exact equality** by Hadamard codes for all $k = 1, r = 2^m - 1$ (`hadamard_krawtchouk_tightness`, proved in Lean 4.36.0) AND by the dual perfect binary Golay code $[23, 11, 8]$ at $k = 3, r = 23$ ($\Pr[0^{23}] = \frac{1}{2048} = (1 + 23 + 253 + 1771)^{-1}$)!

---

## 1. Theorem 1: Method-of-Moments Impossibility Barrier on $K_{r,\dots,r}^{(w)}$

Let $K_{r,\dots,r}^{(w)}$ be the complete $w$-partite $w$-uniform hypergraph on $rw$ variables $\{x_{a,b} : a \in [w], b \in [r]\}$ with $N = r^w$ edges (terms) $T = \{x_{1,b_1}, \dots, x_{w,b_w}\}$.

- **Exact $r$-spreadness:** For any nonempty subset $S \subseteq [w] \times [r]$ of size $s$: if $S$ contains two elements in the same block $a$, then $|\{T : S \subseteq T\}| = 0$; otherwise $S$ hits $s$ distinct blocks and $|\{T : S \subseteq T\}| = r^{w-s} = N \cdot r^{-s}$ with exact equality.
- **Exact moments under i.i.d. $\mathrm{Bernoulli}(q)$:** Writing $S_a = \sum_{b=1}^r x_{a,b} \sim \mathrm{Binomial}(r, q)$, the term count factors as $Y = \prod_{a=1}^w S_a$ with independent factors! Hence:
  $$\mu = \mathbb{E}[Y] = (rq)^w, \qquad \frac{\mathbb{E}[Y^2]}{\mu^2} = \left(\frac{\mathbb{E}[S_1^2]}{(rq)^2}\right)^w = \left(\frac{rq(1-q) + (rq)^2}{(rq)^2}\right)^w = \left(1 + \frac{1-q}{qr}\right)^w.$$
  More generally, for every integer $p \ge 1$, expanding $S_1^p = \sum_{k=1}^{\min(p,r)} S(p,k) \binom{S_1}{k} k!$ gives the exact raw moment:
  $$\frac{\mathbb{E}[Y^p]}{\mu^p} = \left(\frac{1}{r^p}\sum_{k=1}^{\min(p,r)} S(p, k)\,\frac{r!}{(r-k)!}\,q^{k-p}\right)^w.$$
- **Impossibility barrier for ALL even moments $p \ge 2$:** By Jensen's inequality on the convex function $u \mapsto u^{p/2}$ ($p$ even, $p \ge 2$):
  $$\frac{\mathbb{E}[(Y-\mu)^p]}{\mu^p} = \frac{\mathbb{E}[((Y-\mu)^2)^{p/2}]}{\mu^p} \ge \left(\frac{\operatorname{Var}(Y)}{\mu^2}\right)^{p/2} = \left(\left(1 + \frac{1-q}{qr}\right)^w - 1\right)^{p/2}.$$
  This moment bound is $\ge 1$ (completely vacuous!) whenever $(1 + \frac{1-q}{qr})^w \ge 2$. By Bernoulli's inequality (`method_of_moments_variance_barrier` in Lean 4.36.0), whenever $r \le \frac{1-q}{q} w$ (i.e. $r \cdot q_{\mathrm{num}} \le w \cdot (q_{\mathrm{den}} - q_{\mathrm{num}})$), we have $(q_{\mathrm{num}} r + (q_{\mathrm{den}} - q_{\mathrm{num}}))^w \ge 2 (q_{\mathrm{num}} r)^w$, so **every** even-moment Markov bound on $Y$ is $\ge 1$ — even when the distribution is fully product-independent ($t = \infty$)!

---

## 2. Theorem 2: Forensic Stirling-Drop Audit & Multinomial–Cayley Repair

### 2.1 Exact Diagnosis in `arXiv:2611.23109v1` (`writeup.tex`)
In the proof of `lem:piconsistentpseudo` (`writeup.tex`, L1085–1090) and `thm:robust-sunflower-pseudo` (L1120–1130):
1. **Minor typos:** L1085 writes $S_{i_{A_1}}$ inside the product over $j \in \{c_1+1, \dots, m\}$ instead of $S_{i_{A_j}}$; L1089 writes $(a_j w / (rq))^{\sum_{j > c_1} (a_j - 1)}$ instead of $\prod_{j > c_1} (a_j w / (rq))^{a_j - 1}$.
2. **Factor-of-2 weak singleton floor (L1120):** The paper claims $c_1 \ge m - p/2$, whereas $p = c_1 + \sum_{j > c_1} a_j \ge c_1 + 2(m - c_1) = 2m - c_1$ yields the $2\times$-sharper exact floor $c_1 \ge 2m - p$ (`exact_singleton_floor_sharp`).
3. **Silent Stirling partition drop (L1090 + L1128):** L1090 prematurely bounds $a_j \le p$ to obtain $(pw/(rq))^{p-m}$ for each fixed partition $\pi$. Then L1128 replaces $\sum_{\pi: |\pi|=m,\ c_1\text{ sing.}} 1$ by $1$ — **omitting the entire partition count $S_{c_1}(p, m)$!** At $m = p/2, c_1 = 0$, $S_0(p, p/2) = (p-1)!!$ (e.g., $105$ at $p=8, m=4$), which grows as $(p/e)^{p/2}$; simply restoring $S_{c_1}(p, m)$ after L1090 would yield $(p^2 w / (erq))^{p/2}$ and break the theorem's $p \le \eta rq/w$ threshold!

### 2.2 Clean Multinomial–Cayley Repair
Keep the uncollapsed factor $\prod_{j > c_1} a_j^{a_j - 1}$ from `lem:sumconnGpseudo` while summing over all set partitions $\pi$ of $[p]$ with $m$ blocks and $c_1$ singletons ($k = m - c_1 \ge 1$ non-singleton blocks):
$$\sum_{\substack{\pi \text{ of } [p] \\ |\pi|=m,\ \#\text{sing}=c_1}} \prod_{j > c_1} a_j^{a_j - 1} = \frac{p!}{c_1!\, k!} \sum_{\substack{a_1 + \dots + a_k = p - c_1 \\ a_j \ge 2}} \prod_{j=1}^k \frac{a_j^{a_j - 1}}{a_j!}.$$
Applying our three Lean-certified lemmas:
- **Cayley–Factorial Absorption** (`cayley_factorial_absorption`): $a^a \le 4^a a!$ for all $a \ge 1$ (proved via $a^a a! \le (2a)! = \binom{2a}{a}(a!)^2 \le 4^a (a!)^2$), giving $\prod_{j=1}^k \frac{a_j^{a_j - 1}}{a_j!} \le 2^{-k} 4^{p - c_1}$.
- **Stars-and-Bars Composition Count:** $|\{(a_1, \dots, a_k) : \sum a_j = p - c_1,\, a_j \ge 2\}| = \binom{p - c_1 - k - 1}{k - 1} \le 2^{p - c_1 - k - 1}$.
- **Falling Factorial Bound** (`fact_le_fact_mul_pow`): $p! \le m!\, p^{p - m}$, giving $\frac{p!}{c_1!\,k!} = \binom{m}{c_1}\frac{p!}{m!} \le 2^m p^{p - m}$.

Combining all three cancels the $a_j!$ denominators against $a_j^{a_j - 1}$, leaving **only a single** $p^{p - m}$:
$$\sum_{\substack{\pi \text{ of } [p] \\ |\pi|=m,\ \#\text{sing}=c_1}} \prod_{j > c_1} \left(\frac{a_j w}{rq}\right)^{a_j - 1} \le 2^{4p} \left(\frac{p w}{r q}\right)^{p - m}.$$
Together with $c_1 \ge \max(0, 2m - p)$, every $(m, c_1)$ term contributes at most $2^{O(p)} \max(\eta, \gamma)^{\max(p - m,\, m)} \le 2^{O(p)} \max(\eta, \gamma)^{p/2}$, fully restoring Theorem 3.1's $\exp(-\Omega(\min\{t/w, rq/w\}))$ bound!

---

## 3. Theorems 3 & 4: Dual-BCH / Dual-Golay Lower Bounds & Pure-$\mathbb{Q}$ Krawtchouk Dual-LP

Let $\mathcal{D}_1$ be any $2k$-wise independent distribution on $\{0, 1\}^r$ with marginal $q$, and let $\mathcal{D} = \mathcal{D}_1^{\otimes w}$ on $\{0, 1\}^{rw}$ (still exact $2k$-wise independent!). Then $K_{r,\dots,r}^{(w)}(x) = 0$ iff at least one block $a \in [w]$ evaluates to $0^r$, so
$$\Pr_{\mathcal{D}}[K_{r,\dots,r}^{(w)}(x) = 0] = 1 - \left(1 - \Pr_{\mathcal{D}_1}[z = 0^r]\right)^w.$$

- **Lower bound (Dual-BCH):** For $r = 2^m - 1$, the dual of the $k$-error-correcting primitive binary BCH code has dual distance $\ge 2k+1$ (hence exact $2k$-wise independent at $q = 1/2$) and size $|\mathcal{C}| \le (r+1)^k$, giving $\Pr_{\mathcal{D}_1}[0^r] \ge (r+1)^{-k}$. Hence $\Pr_{\mathcal{D}}[K_{r,\dots,r}^{(w)} = 0] \le \delta$ forces $(r+1)^k \ge \Omega(w/\delta)$ (at $\delta \le 1/2$), i.e., $r \ge (w/\delta)^{1/\lfloor t/2 \rfloor} - 1$. In particular, achieving $r = O(\log(w/\delta))$ forces $t = \Omega(\frac{\log(w/\delta)}{\log\log(w/\delta)})$.
- **Matching pure-$\mathbb{Q}$ Krawtchouk upper bound:** For $P_k(x) = \sum_{|S| \le k} \prod_{i \in S} \frac{q - x_i}{1 - q}$, exact $2k$-wise independence gives $\mathbb{E}_{\mathcal{D}_1}[P_k(x)^2] = \mathbb{E}_{\mu_q}[P_k(x)^2] = \sum_{j=0}^k \binom{r}{j}(\frac{q}{1-q})^j = P_k(0^r)$, whence
  $$\Pr_{\mathcal{D}_1}[x = 0^r] \le \frac{\mathbb{E}_{\mathcal{D}_1}[P_k(x)^2]}{P_k(0^r)^2} = \left(\sum_{j=0}^k \binom{r}{j}\left(\frac{q}{1-q}\right)^j\right)^{-1}.$$
- **Exact tightness witnesses (all verified in `verify_derand_sunflower_barriers.py`):**

| Code Family | $r$ | $k$ | $t = 2k$ | $|\mathcal{C}|$ | $\Pr[0^r]$ | Krawtchouk Bound | Exact Equality? |
|---|---:|---:|---:|---:|---:|---:|:---:|
| Hadamard ($m=2$) | 3 | 1 | 2 | 4 | $1/4$ | $1/(1+3) = 1/4$ | **YES** (Lean proved $\forall m$) |
| Hadamard ($m=3$) | 7 | 1 | 2 | 8 | $1/8$ | $1/(1+7) = 1/8$ | **YES** (Lean proved $\forall m$) |
| Hadamard ($m=4$) | 15 | 1 | 2 | 16 | $1/16$ | $1/(1+15) = 1/16$ | **YES** (Lean proved $\forall m$) |
| Dual-BCH $[15, 8]$ | 15 | 2 | 4 | 256 | $1/256$ | $1/(1+15+105) = 1/121$ | Near-tight ($121/256$) |
| **Dual Perfect Golay $[23, 11, 8]$** | **23** | **3** | **6** | **2048** | **$1/2048$** | **$1/(1+23+253+1771) = 1/2048$** | **YES (exact!)** |

---

## 4. Verification Summary

- **Lean 4.36.0 Kernel (`lean/DerandSunflowerBarriers.lean`):**
  - Command: `lean -DwarningAsError=true lean/DerandSunflowerBarriers.lean` -> **`EXIT 0`**, `0 sorry`, `0 warnings`.
  - **8/8 theorems verified, `0 Classical.choice`** (`[propext, Quot.sound]` only):
    `nat_bernoulli_lower`, `method_of_moments_variance_barrier`, `exact_singleton_floor_sharp`, `fact_le_fact_mul_pow`, `binom_fact_identity`, `cayley_factorial_absorption`, `bch_barrier_monotone_base`, `hadamard_krawtchouk_tightness`.
- **Zero-Float Exact-$\mathbb{Q}$ Python Verifier (`src/verify_derand_sunflower_barriers.py`):**
  - Command: `python -W error src/verify_derand_sunflower_barriers.py` -> **`OVERALL: ALL PASS`** (`SHA256-16: d7bdf21a3feeb516`).
  - AST audit: `0` float literals, `0` `float()` calls, `0` `ast.Div` (`/`).
  - Exhaustively checks: 5 brute-force $K_{r,\dots,r}^{(w)}$ hypergraphs ($r$-spread, $\mu$, $\operatorname{Var}$, raw $p=2,3,4$, Jensen $p=4$), 48 sharp linear barrier thresholds, all 4,360 set partitions of $[p]$ ($p = 2, 4, 6, 8$), Hadamard ($r=3,7,15$), Dual-BCH $[15, 8]$ (all 1,365 $4$-tuples), Dual-Golay $[23, 11, 8]$ (primal $d = 7$, exact Krawtchouk equality $1/2048$), and biased Krawtchouk $P_2(x)$ at $(r=5, q=1/3, M=6)$.
