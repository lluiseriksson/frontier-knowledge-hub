# Constant $\Omega(1)$ Approximate-TIE Slack, Constructive Public-Ranking Perturbation, and Sharp $n \in \{2, 3\}$ Bounds for Maximin Share Impossibility (`arXiv:2611.41740`)

- **Target Paper:** Moshe Babaioff & Gefen Frosh, *"On the Limitations of Truthful Maximin Share Approximation"* (`arXiv:2611.41740`, `cs.GT`, 2026).
- **Hub Contribution:** `#165` (`Sweep #164`, `OPP-2026-12-01-188`).
- **Verification Floor:**
  - Pure-stdlib zero-float exact-$\mathbb{Z}/\mathbb{Q}$ verifier: `src/verify_tie_mms_constant_slack_sharp.py` (`OVERALL: ALL PASS`, `SHA-256 = 64340f8bdb8dc8a3a79e00c65a3357e8f033eb3765749c34bf2e188ca3081f7e`).
  - Zero-dependency Lean 4.36.0 proof: `lean/TIEMMSConstantSlackSharp.lean` (`9/9` theorems, `-DwarningAsError=true`, `EXIT=0`, `0 sorry`, `0 warnings`, **`0 Classical.choice`**, `1/9` strictly 0-axiom).

---

## Summary of Unconditional Sharpenings

| Result in `arXiv:2611.41740` | Original Bound / Method | Our Unconditional Sharpening | Gain / Impact |
|---|---|---|---|
| **General $n \ge 3$ approx-TIE slack ($\alpha > 9/10$)** (Sec. 4, Table p. 3) | $\delta \ge \frac{10\alpha - 9}{10\alpha n} = O(1/n)$ on $n+5$ goods; *"slack $o(1/n)$ cannot remove the asymptotic constant gap"* | **Global $q$-Replica Core Obstruction** on $m = n + 5q \le \lfloor \frac{8}{3}n \rfloor$ goods ($1 \le q \le \lfloor n/3 \rfloor$): $\delta \ge \frac{q}{n}\cdot\frac{10\alpha-9}{10\alpha}$; at $q = \lfloor n/3 \rfloor$, **$\delta \ge \frac{\lfloor n/3 \rfloor}{n}\cdot\frac{10\alpha-9}{10\alpha} \ge \frac{10\alpha-9}{50\alpha}$ ($\frac{10\alpha-9}{30\alpha}$ for $3 \mid n$)** | **$\lfloor n/3 \rfloor\times = \Theta(n)$ tightening** ($10\times$ at $n=30$, $100\times$ at $n=300$); eliminates $1/n$ decay completely — **even constant slack $\delta < 1/30$ at $\alpha = 1$ fails!** |
| **Publicly known common strict ranking** (Sec. 4, Steps (ii)–(vi)) | Non-constructive Bolzano–Weierstrass subsequence/compactness on $[0,1]^{2^n|\mathcal{D}|}$; no explicit $\tau_0$, no public-ranking approx-TIE slack | **Constructive finite-$\tau$ proof** for EVERY $0 < \tau < \tau_0(\alpha, \varepsilon, M) = \min\!\left(\frac{\alpha(10-\varepsilon)-9}{P_M}, \frac{9\alpha-8}{P_M}, \frac{q\varepsilon}{P_M}\right)$ ($P_M = \frac{M(M+1)}{2}$) | **0 compactness, 0 subsequences**; extends the full $\Omega(1)$ slack bound to public strict rankings & arbitrary $z \ge 0$ appended zero goods |
| **$n = 2$ approx-TIE slack ($\alpha > 2/3$)** (Sec. 2, line 114) | $\delta \ge \frac{3\alpha - 2}{18 + 6\alpha}$ (`1/24 = 0.04167` at $\alpha = 1$) via fixed $A=(1,3,1,1)$ & $B=(\frac{2}{3}+\varepsilon,\frac{2}{3},\frac{1}{3},\frac{1}{3})$ | Parametric $A_z = (z, z+2, 1, 1)$, $B_{x,\gamma} = (x+\gamma, x, 1-x, 1-x)$ gives exact quadratic $(3\alpha+2)\delta^2 - (10\alpha+8)\delta + (3\alpha-2) \le 0$ (linearized $\frac{3\alpha-2}{10\alpha+8}$) | Strictly tighter for ALL $\alpha \in (2/3, 1]$: **`1.3546×`** at $\alpha=1$ (`0.056440` vs `0.041667`), **`1.4825×`** at $\alpha=0.7$, **`1.5000×`** as $\alpha \downarrow 2/3$ |
| **$n = 3$ approx-TIE slack ($\alpha > 6/7$)** (Sec. 3, line 112) | $\delta \ge \frac{2\eta}{102+\eta}$ ($\eta = 7 - 6/\alpha$; `2/103 = 0.01942` at $\alpha=1$) | Parametric $(T_H, T_L, \mu_A) \downarrow 6/\alpha$ gives exact quadratic $(7\alpha+3)\delta^2 - (23\alpha+24)\delta + (7\alpha-6) \le 0$ (linearized $\frac{7\alpha-6}{23\alpha+24}$) | Strictly tighter for ALL $\alpha \in (6/7, 1]$: **`1.1008×`** at $\alpha = 1$ (`0.021374` vs `0.019417`) |
| **8-good core hypergraph optimality** | Fixed integer weights $(7,6,6,3,3,3,1,1)$ | Exact Farkas dual certificate $(6, 1, 3)$: $6(1-a) + 1(3b) + 3(1-b+2a) = 9 \implies \alpha \ge 9/10$ | Proves `9/10` is the unique minimax optimum on the 8-good core hypergraph |

---

## Theorem 1: Global $q$-Replica Core Obstruction & Constant $\Omega(1)$ Slack

Fix $n \ge 3$, $1 \le q \le \lfloor n/3 \rfloor$, $r = n - 3q \ge 0$, $\alpha \in (9/10, 1]$, and $\varepsilon \in (0, 1)$ with $\alpha(10 - \varepsilon) > 9$.
Construct $m = 8q + r = n + 5q$ goods consisting of $q$ disjoint copies of the 8-good core — $q$ copies of $e$ ($u=7, w=7$), $q$ copies of $d_2$ ($u=6, w=5$), $q$ copies of $d_1$ ($v=6-\varepsilon, u=6, w=4$), $3q$ copies of $b$ ($u=3, w=3$), $2q$ copies of $a$ ($u=1, w=1$) — plus $r$ extra goods ($v=u=10, w=9$).

- **Exact MMS:** $\mu_v = 10 - \varepsilon$ (every $n$-partition with all $v(P_j) > 10 - \varepsilon$ forces $u(P_j) \ge 10$ by $\varepsilon < 1$, hence $u(P_j) = 10$ by $u(G) = 10n$, so the bundle containing $d_1^{(1)}$ has $v \le 10 - \varepsilon$, contradiction) and $\mu_w = 9$ ($w(G) = 9n$).
- **Fairness thresholds:** Every $v$-fair bundle has $u(S) \ge 10$; every $w$-fair bundle has $w(Y) \ge 9$.
- **Global $q$-Replica Bundle Lemma (allowing free disposal & arbitrary cross-copy mixing):** At $(w, v, \dots, v)$, let $Y$ be the $w$-reporter's bundle and suppose $v(Y) < 10$.
  1. $Y$ contains no extra good (else $v(Y) \ge 10$).
  2. Let $k_1 = |Y \cap D_1| \ge 0$. If $k_1 \ge 1$, then $u(Y) - k_1\varepsilon = v(Y) < 10$ with $\varepsilon < 1$ implies $u(Y) \le 9 + k_1$ by integrality; since $w(Y) \le u(Y) - 2k_1$, we obtain $w(Y) \le 9 - k_1 \le 8 < 9$, contradiction (`TIEMMSConstantSlackSharp.q_replica_d1_exclusion`).
  3. Thus $k_1 = 0$, $9 \le w(Y) \le u(Y) \le 9 \implies u(Y) = w(Y) = 9$, excluding all $d_1, d_2$.
  4. At least $3q - 1$ of the $n - 1$ $v$-reporters receive no extra good; their disjoint bundles $S_1, \dots, S_{3q-1}$ lie inside $\text{cores} \setminus Y$ of total $u$-value $30q - 9 = 10(3q - 1) + 1$. Thus $10 \le u(S_j) \le 11$ for all $j$, and every remaining core good of $u$-value $\ge 2$ must belong to $\bigcup_{j=1}^{3q-1} S_j$.
  5. **Case A ($e \notin Y$):** All $3q$ large goods ($q$ of $7$, $2q$ of $6$) belong to $\bigcup_{j=1}^{3q-1} S_j$. Since every bundle with $u(S_j) \le 11$ holds at most $1$ large good ($6 + 6 = 12 > 11$), $\sum_{j=1}^{3q-1} (\text{\# large in } S_j) \le 3q - 1 < 3q$, contradiction (`TIEMMSConstantSlackSharp.q_replica_caseA_obstruction`).
  6. **Case B ($e \in Y$):** Since $7 + 3 = 10 > 9$, $Y$ must consist of one $e$ and two $a$'s, leaving $q - 1$ goods of $7$, $2q$ goods of $6$, $3q$ goods of $3$, and $2q - 2$ goods of $1$. Every bundle $S_j$ with $10 \le u(S_j) \le 11$ containing a $6$ must contain at least one $1$ (since $6 + 3 + 3 = 12 > 11$ and $6 + 3 = 9 < 10$), requiring at least $2q$ goods of $1$, contradicting $2q - 2 < 2q$ (`TIEMMSConstantSlackSharp.q_replica_caseB_obstruction`).
- **Constant $\Omega(1)$ Slack Consequence:** At $(v, \dots, v)$, $v(G) = 10n - q\varepsilon$, so some agent $i$ has $\mathbb{E}[v(X_i)] \le 10 - \frac{q\varepsilon}{n}$, while deviating to $w$ guarantees $v(Y_i) \ge 10$. Approximate TIE yields $10(1 - \delta) \le 10 - \frac{q\varepsilon}{n} \implies \delta \ge \frac{q\varepsilon}{10n}$; letting $\varepsilon \uparrow 10 - 9/\alpha$ gives
  $$\delta \ge \frac{q}{n}\cdot\frac{10\alpha - 9}{10\alpha}.$$
  At $q = \lfloor n/3 \rfloor$, $5\lfloor n/3 \rfloor \ge n$ for all $n \ge 3$ and $3\lfloor n/3 \rfloor = n$ whenever $3 \mid n$ (`TIEMMSConstantSlackSharp.q_replica_constant_slack_frontier`). Exhaustive subset verification confirms all `256` masks for $q=1$ (`2` critical $Y$'s) and all `65,536` masks for $q=2$ (`92` critical $Y$'s across `3` complement profiles) are blocked.

---

## Theorem 2: Constructive Finite-$\tau$ Public-Strict-Ranking Proof (Zero Compactness)

Append any $z \ge 0$ zero-valued goods ($M = n + 5q + z$, $P_M = M(M+1)/2$), order all goods in the compatible weak order $\text{extra} \succeq e \succeq d_2 \succeq d_1 \succeq b \succeq a \succeq \text{zero}$, and set $v^\tau(g_j) = v(g_j) + (M + 1 - j)\tau$, $w^\tau(g_j) = w(g_j) + (M + 1 - j)\tau$.
For EVERY explicit $0 < \tau < \tau_0(\alpha, \varepsilon, M) := \min\!\left(\frac{\alpha(10-\varepsilon)-9}{P_M}, \frac{9\alpha-8}{P_M}, \frac{q\varepsilon}{P_M}\right)$:
- Both $v^\tau$ and $w^\tau$ strictly respect $g_1 \succ \cdots \succ g_M$;
- $\mu_{v^\tau} \ge 10 - \varepsilon$ and $\mu_{w^\tau} \ge 9$, while $u(S) \le 9 \implies v^\tau(S) \le 9 + P_M\tau < \alpha(10-\varepsilon)$ and $w(Y) \le 8 \implies w^\tau(Y) \le 8 + P_M\tau < 9\alpha$;
- Thus the Global $q$-Replica Bundle Lemma applies directly at finite $\tau$ (no subsequences or compactness!), yielding $v^\tau(Y_i) \ge 10$ and $\delta \ge \frac{q\varepsilon - P_M\tau}{10n} > 0$ (`TIEMMSConstantSlackSharp.constructive_public_ranking_finite_tau`).

---

## Theorem 3: Tightened $n = 2$ and $n = 3$ Parametric Approximate-TIE Slack Bounds

- **$n = 2$ ($\alpha \in (2/3, 1]$):** Replacing fixed $A=(1,3,1,1), B=(\frac{2}{3}+\varepsilon, \frac{2}{3}, \frac{1}{3}, \frac{1}{3})$ with $A_z = (z, z+2, 1, 1)$ ($z \downarrow \frac{2}{\alpha} - 2$) and $B_{x,\gamma} = (x+\gamma, x, 1-x, 1-x)$ ($x \downarrow 1 - \frac{\alpha}{2}$, $\gamma \uparrow \frac{3\alpha-2}{2}$) cancels $\alpha$ in $2(1-x)(z+3) \to 2 + \alpha$, yielding the exact quadratic bound $(3\alpha+2)\delta^2 - (10\alpha+8)\delta + (3\alpha-2) \le 0$ and linearized bound $\delta \ge \frac{3\alpha-2}{10\alpha+8} > \frac{3\alpha-2}{6\alpha+18}$ (`TIEMMSConstantSlackSharp.two_agent_parametric_slack_domination`). At $\alpha = 1$: $\delta \ge \frac{9 - 2\sqrt{19}}{5} \approx 0.056440$ vs `1/24 = 0.041667` (`1.3546×`).
- **$n = 3$ ($\alpha \in (6/7, 1]$):** Scaling $T_H, T_L, \mu_A \downarrow 6/\alpha$ reduces the Step-2 slack multiplier $T_L + 2T_H + 6$ from `27` to `18/α + 6` (`24` at $\alpha=1$), yielding $(7\alpha+3)\delta^2 - (23\alpha+24)\delta + (7\alpha-6) \le 0$ and linearized bound $\delta \ge \frac{7\alpha-6}{23\alpha+24} > \frac{2\eta}{102+\eta}$ for all $\alpha \in (6/7, 1]$ (`TIEMMSConstantSlackSharp.three_agent_parametric_slack_domination`). At $\alpha = 1$: $\delta \ge \frac{47 - \sqrt{2169}}{20} \approx 0.021374$ vs `2/103 = 0.019417` (`1.1008×`).

---

## Reproduction

```bash
python -W error contributions/2026-12-01_tie_mms_constant_slack_sharp/src/verify_tie_mms_constant_slack_sharp.py
lean -DwarningAsError=true contributions/2026-12-01_tie_mms_constant_slack_sharp/lean/TIEMMSConstantSlackSharp.lean
```
