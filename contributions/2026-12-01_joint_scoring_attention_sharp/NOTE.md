# Proof Counterexamples, Exact Repairs, and 2×–4× Tighter Minimal Penalty Constants for Joint Scoring Attention Mechanisms (`arXiv:2611.41843`)

- **Target Paper:** Rubi Hudson, Baram Sosis & Artem Petrov, *"Decision-Relevant Predictions: Attention Management with Joint Scoring Rules"* (`arXiv:2611.41843`, `cs.GT / cs.AI`, 2026).
- **Hub Contribution:** `#167` (`Sweep #168`, `OPP-2026-12-01-192`).
- **Verification Floor:**
  - Pure-stdlib zero-float exact-$\mathbb{Z}/\mathbb{Q}$ verifier: `src/verify_joint_scoring_attention_sharp.py` (`OVERALL: ALL PASS`, `SHA-256 = 74d0b26d80cc0a97d39674d0e1be6a976a49d20ce9de48dc2aaf981149846878`).
  - Zero-dependency Lean 4.36.0 proof: `lean/JointScoringAttentionSharp.lean` (`8/8` theorems, `-DwarningAsError=true`, `EXIT=0`, `0 sorry`, `0 warnings`, **`0 Classical.choice`**, `1/8` strictly 0-axiom).

---

## Summary of Counterexamples, Repairs & Unconditional Sharpenings

| Component in `arXiv:2611.41843` | Issue / Original Constant | Our Counterexample, Repair & Sharpening |
|---|---|---|
| **Theorem 3.4 Proof (Memoryless Second Opinion, Lines 480 & 488)** | Line 480 claims refining $\Pi_i \notin \mathcal{R}^S_\delta$ is a dominant strategy for Agent $i+1$; Line 488 claims Agent $i$ could profitably deviate to $\Pi_{i+1} \in \mathcal{R}^S_\delta$. | **Explicit 5-partition counterexample** on $\Omega=\{1,2,3,4,5\}$ refutes **both** Lines 480 & 488 (`u2(jump Pi^*) = 3/5 >> 1/20 = u2(refine Pi_B)` and `u1(Pi_A) = 12/5 >> 3/10 = u1(Pi^*)`) + **complete repaired dichotomy** (`S(Pi_i) >= S(Pi^*)` vs `S(Pi_i) < S(Pi^*)`, `memoryless_so_repaired_dichotomy`). |
| **Theorem 3.2 (Second Opinion, Line 219)** | Uses `(a=2, b=1, C=4)` on $S \in [0, 1]$ (`4` penalty). | **Exact sharp threshold** `b > 0, a > b, C > a` on `[0, 1]` and exact **`C = a = 2`** on open `(0, 1)` (like the paper's sigmoid $S \in (0, 1)$!) — **`2×` smaller penalty** (`second_opinion_sharp_sufficiency`, `second_opinion_open_vs_closed_boundary`). |
| **Theorem 3.3 (Rebuttal, Line 235)** | Uses `(a=4, b=2, c=1; P_reb=4, P_fail=8)` (penalty swing `12`). | **Exact sharp threshold** `c > 0, b > c, a-b+c > 0, P_reb > c, P_fail > a`; optimal integer `(a=2, b=2, c=1; P_reb=1, P_fail=2)` on `(0, 1)` cuts penalty swing **`12 → 3` (`4.0×` reduction)** (`rebuttal_sharp_sufficiency`). |
| **Theorem 3.7 (Zero-Sum Second Opinion, Line 318)** | $\alpha(P^i, P^j) = \frac{8}{\min(\mathbb{E}_{p^i_{\tilde a}}[\Delta_{ij}], \mathbb{E}_{p^j_{\tilde a}}[\Delta_{ji}])}$ whenever $D(P^1_{\Pi_2}) \ne D(P^2_{\Pi_2})$. | **Exact `8 / 0` division-by-zero counterexample** under utility ties (or general $D$) when $D(P^1) \ne D(P^2)$ yet $p^1_{\tilde a} = p^2_{\tilde a}$ + **exact repaired guard** (`p^1_{\tilde a} != p^2_{\tilde a}`, guaranteeing strictly positive Brier divergence $2(p-q)^2 > 0$, `brier_bregman_strict_positivity`) + sharp numerator **`M = 4`** (for `C = 2`, vs `8`). |
| **Figure 1 & Prop. C.1 (Cognitive Costs)** | Floating-point utilities & Appendix C hierarchy. | Exact rational verification of all 4 partitions in Figure 1 + formalized welfare chain $W(\Pi^{*+}) \ge W(\Pi^*) > W(\Pi_\Omega)$ (`cognitive_cost_welfare_hierarchy`). |

---

## 1. Counterexample to Theorem 3.4's Proof (Lines 480 & 488) and Complete Repair

On $\Omega = \{1,2,3,4,5\}$, define five partitions with strictly coarsening-monotone simplicity $S \in (0, 1)$ and binary decision rule $D \in \{0, 1\}$:
- $\Pi_0 = \{\{1,2\},\{3,4,5\}\}$, $S = 5/10$, $D = 1$;
- $\Pi_A = \{\{1\},\{2\},\{3,4,5\}\} \in \mathcal{R}^>_{\Pi_0}$, $S = 2/10$, $D = 0$;
- $\Pi_B = \{\{1\},\{2\},\{3\},\{4,5\}\} \in \mathcal{R}^>_{\Pi_A}$, $S = 1/10$, $D = 1$;
- $\Pi_\Omega = \{\{1\},\{2\},\{3\},\{4\},\{5\}\} \in \mathcal{R}^>_{\Pi_B}$, $S = 5/100$, $D = 0$;
- $\Pi^* = \{\{1,2,3\},\{4\},\{5\}\}$ (incomparable to $\Pi_0, \Pi_A, \Pi_B$), $S = 8/10$, $D = 0$ (and all refinements have $D = 0$, so $\Pi^* \in \mathcal{R}^S_\delta$ is uniquely optimal).

At $\Pi_1 = \Pi_A \notin \mathcal{R}^S_\delta$:
- The only decision-changing refinement of $\Pi_A$ is $\Pi_B$, which Agent 3 refines to $\Pi_\Omega$ (earning $21/10 > 7/10$), leaving Agent 2 with payoff $u_2(\Pi_B) = S(\Pi_B) - S(\Pi_\Omega) = 1/20$ (`memoryless_so_double_change_identity`).
- Jumping directly to $\Pi^* \notin \mathcal{R}_{\Pi_A}$ terminates next turn and yields $u_2(\Pi^*) = S(\Pi^*) - S(\Pi_A) = 3/5 \gg 1/20$, **refuting Line 480**.
- Because Agent 2 does not refine $\Pi_A$ ($\mathbbm{1}_{1,2} = 0$), Agent 1 at Turn 1 facing $\Pi_0$ earns $u_1(\Pi_A) = 2 + 2S(\Pi_A) = 12/5 \gg 3/10 = u_1(\Pi^*)$, **refuting Line 488** (which overlooked Agent 1's $+2$ decision-change bonus from refining $\Pi_0 \to \Pi_A$).

**Exact Repair (`memoryless_so_repaired_dichotomy`):** Whenever $\Pi_i \notin \mathcal{R}^S_\delta$ satisfies **$S(\Pi_i) \ge S(\Pi^*)$**, every jump to $\Pi' \in \mathcal{R}^S_\delta$ earns $S(\Pi') - S(\Pi_i) \le 0 < S(\Pi_{i+1}) - S(\Pi_{i+2})$, so refining strictly dominates jumping. Conversely, when $S(\Pi_i) < S(\Pi^*)$, Agent $i+1$ either refines $\Pi_i$ (decreasing distance to $\Pi_\Omega$) or jumps to a strictly simpler partition (including $\Pi^*$), guaranteeing finite SPE termination in $\Pi^*$.

---

## 2. Exact Sharp Penalty Constants (Theorems 3.2 & 3.3)

- **Second Opinion (`a S_1 - b S_2 - C I` on $S \in [0, 1]$):** Necessary & sufficient SPE conditions are $b > 0$, $a > b$, and $C > a$ (exact $C = a$ on open $(0, 1)$; exact boundary tie at $C = a$ on $[0, 1]$). For `(a=2, b=1)`, `C = 2` on `(0, 1)` halves the paper's `C = 4`.
- **Rebuttal (`a S_1 - b S_2 + c S_3 + {0, +P_reb, -P_fail}` on $S \in [0, 1]$):** Necessary & sufficient SPE conditions are $c > 0$, $b > c$, $a - b + c > 0$, $P_{\mathrm{reb}} > c$, $P_{\mathrm{fail}} > a$. The optimal integer choice `(a=2, b=2, c=1; P_reb=1, P_fail=2)` on `(0, 1)` reduces the total penalty swing from `4 + 8 = 12` to `1 + 2 = 3` (**`4.0×` tighter**), verified by exhaustive 3-turn backward induction.

---

## 3. Division-by-Zero Repair in Theorem 3.7

When $D(P^1_{\Pi_2}) \ne D(P^2_{\Pi_2})$ while $\tilde a = \mathcal{D}(P^1_{\Pi_2}, P^2_{\Pi_2})$ has $p^1_{\tilde a} = p^2_{\tilde a}$ (e.g., under exact utility ties as in Figure 1 or non-EU rules), both Bregman divergences vanish and Line 318 evaluates `8 / 0`. Guarding scaling on $D(P^1_{\Pi_2}) \ne D(P^2_{\Pi_2}) \wedge p^1_{\tilde a} \ne p^2_{\tilde a}$ (with tie-consistent $\mathcal{D}$) guarantees strict positivity (`brier_bregman_strict_positivity`) and sharp numerator `M = 4` when paired with `C = 2`.

---

## Reproduction

```bash
python -W error contributions/2026-12-01_joint_scoring_attention_sharp/src/verify_joint_scoring_attention_sharp.py
lean -DwarningAsError=true contributions/2026-12-01_joint_scoring_attention_sharp/lean/JointScoringAttentionSharp.lean
```
