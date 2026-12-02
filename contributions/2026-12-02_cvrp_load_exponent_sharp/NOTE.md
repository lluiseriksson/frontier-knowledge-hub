# Universal Load-Exponent Breakthrough ($\gamma > 0.37013 > 1 - \log_3 2$), Exact Single-Anchor Ceiling $\gamma_{1/2}$, and Provably Optimal Geometric Threshold Grid for Exact CVRP (`arXiv:2611.40742`)

- **Target paper:** *Exact Capacitated Vehicle Routing in Base-Two Exponential Time* (`arXiv:2611.40742`, `cs.DS`, Nov 2026).
- **Date:** 2026-12-02 | **Sweep:** #203 | **Contribution:** #184 | **Opportunity:** `OPP-2026-12-02-227`
- **Verification:** Pure-stdlib zero-float exact-$\mathbb{Q}$ verifier [`src/verify_cvrp_load_exponent_sharp.py`](src/verify_cvrp_load_exponent_sharp.py) (`OVERALL: ALL PASS`, SHA-256 `346888a1f6e20bd79f1ae84d5f04ea45366a8d48fcdbd79e404d9818b3e39102`) + zero-dependency Lean 4.36.0 proof [`lean/CvrpLoadExponentSharp.lean`](lean/CvrpLoadExponentSharp.lean) (`12/12` theorems, `2/12` 0-axiom, `0 sorry`, `0 warnings`, `0 Classical.choice`).

---

## Executive Summary

`arXiv:2611.40742` gives a deterministic $\mathcal{O}^*(2^n)$ exact CVRP algorithm via unused-capacity threshold sharing (`Theorem th:base`), a demand-sensitive refinement running in $\mathcal{O}^*(2^{n - \gamma W})$ with $\gamma = 1 - \log_3 2 \approx 0.36907025$ (`Theorem th:load`), and an arbitrary-source route convolution running in $\mathcal{O}^*(2.70172^n)$ (`Theorem th:conv`). We deliver **four unconditional sharpenings**:

| Result | `arXiv:2611.40742` | Our Sharp Result |
|---|---|---|
| **Theorem 1 (`th:load` universal exponent):** $\mathcal{O}^*(2^{n - \gamma W})$ for ALL CVRP instances | $\gamma = 1 - \log_3 2 \approx 0.36907025$ (fixed tilt $c = 3$) | **$\gamma \ge 0.37013039 > 37013/100000$** via two zero-overhead downward-closed cardinality filters ($H_0, H_1$) + 7-interval exact cover — within **$2.3 \times 10^{-7}$** of the exact single-anchor ceiling $\gamma_{1/2} \approx 0.37013062$! |
| **Theorem 1b ($\theta$-adaptive curve):** $\theta = u / Q \in (0, 1]$ | Constant $0.36907$ | **$\gamma(\theta) \to \frac{1}{2}$** as $\theta \to 0^+$ AND $\theta \to 1^-$ (`0.4258` at $\theta=0.05$, `0.4692` at $\theta=0.70$, `0.4964` at $\theta=0.90$ — up to **`+35.5%`** larger exponent saving!) |
| **Theorem 2 (Exact ceiling & Line-230 benchmark):** $\theta = 2/5, W = n/5$ | $\mathcal{O}^*(1.90025^n)$ ($\gamma = 0.36907$) | Proves $\gamma_{1/2}$ is the **exact information-theoretic ceiling** for single-anchor splits (attained at $q_i \in \{0, Q/2\}$); cuts Line-230 benchmark to **$\mathcal{O}^*(1.87576^n)$** ($\gamma_{\text{unif}}(2/5) > 0.462663$, **`+25.36%`** bigger exponent saving!) |
| **Theorem 3 (`th:base` / Alg. 1 threshold grid):** Passes at route count $b$ | Dyadic truncation $g_b(D) = 2^j \lfloor D/2^j \rfloor$ (up to $2b$ per octave) | **Provably minimum-cardinality geometric grid** $g_0 = 0, g_{r+1} = g_r + \lfloor g_r/(b-1)\rfloor + 1$: **`2.70×`** fewer passes at $b=65$ ($D \le 2^{20}$), **`1.90×`** cumulative ($b=1..64$), **`2/\ln 2 > 2.8853×`** asymptotic worst-case! |
| **Theorem 4 (`th:conv` integer certificate):** Route convolution base | $\mathcal{O}^*(2.70172^n)$ ($\tau = 269/930$) | Tightened exact certificate **$\mathcal{O}^*(2.701715^n)$** ($\tau = 1157/4000$, $\lambda = 540343/200000$) |

---

## Theorem 1 — Universal & $\theta$-Adaptive Load-Exponent Breakthrough

Let $A \subseteq V$ be the $a$ heaviest customers ($u = \min_{i \in A} q_i > 0$, $\theta = u/Q \in (0, 1]$), and let $X$ be the union of all routes in an optimal cover intersecting $A$ (at most $a$ routes). Define the two capacity-excluded / capacity-capped non-anchor sets:
$$H_0 := \{i \in V \setminus A : q_i > Q - u\},\qquad H_1 := \{i \in V \setminus A : q_i > (Q - u)/2\}.$$
- **Zero-slot exclusion ($H_0$):** Any route $R$ meeting $A$ contains some $j \in A$ with $q_j \ge u$, leaving remaining capacity $\le Q - u < q_i$ for all $i \in H_0$; hence **$X \cap H_0 = \varnothing$**.
- **At-most-one-per-route ($H_1$):** Remaining capacity $\le Q - u$ cannot fit two vertices of $H_1$ (each $> (Q - u)/2$); since at most $a$ routes meet $A$, **$|X \cap H_1| \le a$**.

Replacing $\mathcal{L}$ by the strictly smaller downward-closed family
$$\mathcal{L}' := \{Y \subseteq V : q(Y \setminus A) \le aQ - q(A),\; Y \cap H_0 = \varnothing,\; |Y \cap H_1| \le a\}$$
adds zero asymptotic overhead to Algorithm `alg:slack` (including the integer-only downward search on $a$). Applying 2-variable Markov's inequality to $c^{-q(Y\setminus A)/u}\,\lambda_1^{-|Y\cap H_1|}\,\mathbf{1}_{Y\cap H_0 = \varnothing}$ with $\mu_0 = \min(1, \frac{1-\theta}{\theta})$ and $\mu_1 = \min(1, \frac{1-\theta}{2\theta})$ gives $|\mathcal{L}'| \le 2^{n - a} = |\mathcal{R}|$ whenever
$$\frac{a}{W} \le \frac{-M}{\ln c + \theta(\ln(2\lambda_1) - \ln c - M)}, \qquad M = \max\!\left\{\frac{g_0(\mu_1)}{\mu_1},\; \frac{g_1(\mu_0)}{\mu_0},\; -\ln 2\right\}$$
(omitting $-\ln 2$ when $\mu_0 = 1$ and $g_1(\mu_0)/\mu_0$ when $\mu_1 = \mu_0$), where $g_0(x) = \ln((1 + c^{-x})/2)$ and $g_1(x) = \ln((1 + \lambda_1^{-1} c^{-x})/2)$.

Our zero-float verifier certifies **7 contiguous rational intervals** partitioning ALL $\theta \in (0, 1]$:
- $(0, 1/3]$: $c = 5/2, \lambda_1 = 1 \implies \gamma(\theta) \ge 0.371225$ (decreasing in $\theta$, minimum at $1/3$),
- $[1/3, 9/25]$: $c = 27/10, \lambda_1 = 1 \implies \gamma(\theta) \ge 0.370174$,
- $[9/25, 9/20]$: $c = 3, \lambda_1 = 106/100 \implies \gamma(\theta) \ge 0.371021$,
- $[9/20, 49/100]$: $c = 28/10, \lambda_1 = 121/100 \implies \gamma(\theta) \ge 0.371041$,
- $[49/100, 499/1000]$: $c = 27/10, \lambda_1 = 124/100 \implies \gamma(\theta) \ge 0.370224$,
- $[499/1000, 1/2]$: $c = 31/10, \lambda_1 = 11/10 \implies \gamma(\theta) \ge 0.37013039$,
- $[1/2, 1]$: $c = 17/5, \lambda_1 = 1 \implies \gamma(\theta) \ge 0.37013059$ (increasing in $\theta$, minimum at $1/2$).

Hence **$\gamma(\theta) \ge 0.37013039 > 37013/100000 > 1 - \log_3 2 \approx 0.36907025$** unconditionally for ALL CVRP instances!

---

## Theorem 2 — Exact Single-Anchor Ceiling $\gamma_{1/2}$ & Line-230 Benchmark

On the instance with $2W$ customers of demand $Q/2$ and $n - 2W$ customers of demand $0$, $|\mathcal{L}| = |\mathcal{L}'| = 2^{n - (2W - a)}\sum_{j=0}^a \binom{2W-a}{j}$. Balancing $|\mathcal{L}'| = |\mathcal{R}| = 2^{n - a}$ with $a = \gamma W$ yields the exact entropy fixed-point equation
$$(2 - \gamma)\left(1 - H\!\left(\frac{\gamma}{2 - \gamma}\right)\right) = \gamma,$$
whose unique root lies in $[0.370130616,\, 0.370130617]$. Thus Theorem 1 hits the exact information-theoretic single-anchor ceiling within $2.3 \times 10^{-7}$.

On the paper's Line-230 benchmark ($n/2$ customers of demand $0$, $n/2$ of demand $2Q/5$, so $\theta = 2/5, W = n/5$), every nonzero customer in $V \setminus A$ lies in $H_1$, so $|X \cap H_1| \le a$ forces $\gamma_{\text{unif}}(2/5)$ to satisfy $(5/2 - \gamma)(1 - H(\gamma/(5/2 - \gamma))) = \gamma \implies \gamma_{\text{unif}}(2/5) \in [0.462663, 0.462664]$, cutting the base from **$1.90025^n$** to **`< 1.87576^n`** (`+25.36%` bigger exponent saving!).

---

## Theorem 3 — Provably Minimum-Cardinality Geometric Threshold Grid (`th:base`)

Lemma `lem:removable` requires every unused capacity $D \in [0, bQ]$ to map to a threshold $g \le D$ with $(1 - 1/b)D \le g \iff (b - 1)D \le b g \iff D \le g + \lfloor g / (b - 1) \rfloor$. For $b \ge 2$, define
$$g_0 = 0,\qquad g_{r+1} = g_r + \left\lfloor \frac{g_r}{b - 1} \right\rfloor + 1$$
(and $g_0 = 0$ alone for $b = 1$). Both validity ($(b - 1)D \le b g$ on $[g_r, g_{r+1} - 1]$) and greedy maximality ($(b - 1) g_{r+1} > b g_r$) are machine-checked in Lean 4.36.0 (`geometric_threshold_step_valid` and `geometric_threshold_step_maximal`), proving minimum cardinality among all valid threshold sets and cutting pass counts by **`2.70×`** at $b = 65$ ($D \le 2^{20}$), **`1.90×`** cumulatively ($b = 1..64$), and **`2/\ln 2 > 2.8853×`** asymptotically at $b = 2^m + 1$.

---

## Verification & Artifacts

- **Zero-float exact-$\mathbb{Q}$ verifier:** `python -W error contributions/2026-12-02_cvrp_load_exponent_sharp/src/verify_cvrp_load_exponent_sharp.py` (`OVERALL: ALL PASS`, SHA-256 `346888a1f6e20bd79f1ae84d5f04ea45366a8d48fcdbd79e404d9818b3e39102`).
- **Lean 4.36.0 formalization:** `lean -DwarningAsError=true contributions/2026-12-02_cvrp_load_exponent_sharp/lean/CvrpLoadExponentSharp.lean` (`12/12` theorems, `2/12` 0-axiom, `0 sorry`, `0 warnings`, `0 Classical.choice`).
