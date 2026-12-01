# Subcubic Quantitative Stability Gap, Complete Equality Classification, and Universal $\Theta(\sqrt{\Delta})$ Extremal Scaling for Saturation Number vs. Harmonic Index (`arXiv:2611.37533`)

**Target preprint:** Jakub Zabrzeski, *The saturation number is at most the harmonic index in subquartic graphs*, `arXiv:2611.37533` (Nov 2026).  
**Author:** Lluis Eriksson (`editor@airr.science`) — CC-BY-4.0 (note), MIT (code & Lean 4).

---

## Summary of Results

Zabrzeski (`arXiv:2611.37533`) settled Gupta's conjecture by proving $\mu^*(G) \le H(G)$ for every subquartic graph ($\Delta(G) \le 4$), and observed that the subdivided star $S_5^*$ ($\Delta = 5$) breaks the inequality with $\mu^*(S_5^*)/H(S_5^*) = 21/20 = 1.05$. Note that the subdivided-star family $S_\Delta^*$ satisfies $\mu^*(S_\Delta^*)/H(S_\Delta^*) = \frac{3(\Delta+2)}{2(\Delta+5)} < \frac{3}{2}$ for all $\Delta$, leaving open: (i) equality characterization and quantitative stability for $\Delta \le 3$ and $\Delta = 4$, and (ii) the true extremal growth of $\sup_{\Delta(G) \le \Delta} \mu^*(G)/H(G)$ for $\Delta \ge 5$.

We establish four exact, formally verified results:

1. **Subcubic ($\Delta \le 3$) Quantitative Stability Gap $H(G) - \mu^*(G) \ge \frac{2}{15}|P|$ & Complete Equality Classification:**
   Specializing Zabrzeski's weight framework to $\Delta(G) \le 3$ with
   $$f^{(3)}(d, s) = \min_{2 \le k \le 3}\left(\frac{2}{d+k} - \frac{1}{k+s}\right), \qquad g^{(3)}(3, R) \equiv u^{(3)}_3 = \frac{1}{6}$$
   **completely eliminates exceptional-edge packet pairing** (every single edge between $P$-edges is individually nonnegative: $\frac{2}{d+e} - u^{(3)}_d - u^{(3)}_e \in \{\frac{1}{30}, 0\}$). Every active matching edge $ab \in P$ carries strictly positive surplus ($\ge \frac{3}{10}$ for two-active, $\ge \frac{2}{15}$ for one-active, $\ge \frac{1}{6}$ for anchored), proving for **every** subcubic graph $G$:
   $$H(G) - \mu^*(G) \ge \frac{2}{15}\, |P|.$$
   - **Complete Subcubic Equality Characterization:** For $\Delta(G) \le 3$, $H(G) = \mu^*(G)$ **if and only if** every connected component of $G$ belongs to $\{K_1, K_2, C_4, K_4, K_{3,3}\}$.
   - **Universal Gap:** Every connected subcubic graph $G \notin \{K_1, K_2, C_4, K_4, K_{3,3}\}$ obeys $H(G) - \mu^*(G) \ge \frac{2}{15}$ (compare $S_3^*$'s gap $\frac{1}{5} = \frac{3}{15}$).

2. **Independent Exact-$\mathbb{Q}$ Audit of `arXiv:2611.37533` & Non-Regular Subquartic Equality ($S_4^*$):**
   We independently verify all $12 + 6 + 18$ rational entries in `Tables 1–3`, `eq:ordinary-pair`, and `eq:pair-comp` of `arXiv:2611.37533` in exact $\mathbb{Q}$, and observe that the non-regular subquartic graph $S_4^*$ achieves exact equality $H(S_4^*) = \mu^*(S_4^*) = 4$, showing that the subcubic regular-only equality classification strictly breaks at $\Delta = 4$.

3. **Unbounded $\Omega(\sqrt{\Delta})$ Growth via Bipartite Coronas $G_{\Delta, r} = K_{r, \Delta}^+$ (Shattering $S_\Delta^*$'s $3/2$ Ceiling):**
   Let $G_{\Delta, r}$ ($1 \le r \le \Delta - 1$) be $K_{r, \Delta}$ with one pendant leaf attached to each vertex of the $\Delta$-part. Then $\Delta(G_{\Delta, r}) = \Delta$, $\mu^*(G_{\Delta, r}) = \Delta$ (every vertex of the independent $\Delta$-part must be matched to cover its leaf), and
   $$\frac{H(G_{\Delta, r})}{\mu^*(G_{\Delta, r})} = \frac{2r}{\Delta + r + 1} + \frac{2}{r + 2}.$$
   - **Exact Phase Transition at $\Delta = 8$:** For $\Delta \in \{4, 5, 6, 7\}$, $r = 1$ ($S_\Delta^*$) is optimal within this family; at $\Delta = 8$, $G_{8, 2}$ gives $\frac{22}{19} > \frac{15}{13}$ (`286 > 285`), strictly beating $S_8^*$.
   - **Surpasses $S_\Delta^*$'s $3/2$ Ceiling at $\Delta = 20$:** $G_{20, 3}$ achieves $\mu^*/H = \frac{20}{13} > \frac{3}{2}$.
   - **Unbounded $\Omega(\sqrt{\Delta})$ Scaling:** Along $\Delta = t^2, r = t$ ($t \ge 2$), $\frac{H}{\mu^*} = \frac{2t}{t^2+t+1} + \frac{2}{t+2} < \frac{4}{t}$, proving constructively for all $t \ge 2$ that
     $$\sup_{\Delta(G) \le \Delta} \frac{\mu^*(G)}{H(G)} \ge \left(\frac{1}{4} - o(1)\right)\sqrt{\Delta} \longrightarrow +\infty.$$

4. **Matching Universal $\Theta(\sqrt{\Delta})$ Upper Bounds for ALL Graphs & ALL Matchings ($\mu^*(G) \le \nu(G)$):**
   - **Equal-Split Charging (2-identity algebraic proof for all $\Delta \ge 1$):** Charging each matching edge $uv \in M$ its own weight plus half of every incident non-matching edge gives $w_\Delta(a, b) = \frac{2}{a+b} + \frac{a-1}{a+\Delta} + \frac{b-1}{b+\Delta}$. Via the exact concavity identity $\frac{u}{u+D} + \frac{v}{v+D} - \frac{u+v}{u+v+D} = \frac{uv(u+v+2D)}{(u+D)(v+D)(u+v+D)} \ge 0$ and quadratic square $(q+1)(x^2+4q^2-4) - 2x(x+2q^2-2) = (q-1)(x-2(q+1))^2 \ge 0$ ($q = \sqrt{(\Delta+1)/2}$), every graph with $\Delta(G) \le \Delta$ obeys:
     $$\mu^*(G) \le \nu(G) \le \frac{\sqrt{(\Delta+1)/2} + 1}{2}\, H(G) = \left(\frac{1}{2\sqrt{2}} + o(1)\right)\sqrt{\Delta}\, H(G).$$
   - **Sharp Asymmetric Charging (within `1.1716×` of the `1/4` lower bound!):** Assigning each vertex of degree $k \ge 2$ the per-edge demand $\lambda(k) = W \cdot \frac{\max(0, k - K)}{(k - 1)(k + K)}$ with $K = 1/W := \frac{\sqrt{\Delta}}{2+\sqrt{2}} + \frac{3}{2}$ satisfies (i) matching cover via $(x+1)(y+1)(x+y) - 2(y+1)(x+y) - 2(x+1)(x+y) + 2(x+1)(y+1) = uv(u+v+4) \ge 0$ and (ii) edge feasibility $\lambda(a) + \lambda(k) \le \frac{2}{a+k}$ via $(k-1)(k+K) - k(k-K) = (2K-1)k - K \ge 0$ and AM-GM $\frac{(s+c)(s+2c+2)}{s} \ge (\sqrt{c}+\sqrt{2c+2})^2$, proving unconditionally for **all** $\Delta \ge 1$:
     $$\mu^*(G) \le \nu(G) \le \left(\frac{\sqrt{\Delta}}{2 + \sqrt{2}} + \frac{3}{2}\right) H(G) \approx \left(0.29289\sqrt{\Delta} + 1.5\right) H(G).$$
   Together with Result 3, this pins the exact extremal order of both $\sup_{\Delta(G) \le \Delta} \mu^*(G)/H(G)$ and $\sup_{\Delta(G) \le \Delta} \nu(G)/H(G)$ to **$\Theta(\sqrt{\Delta})$** with tight asymptotic constants inside **`[0.2500, 0.2929]`**!

---

## Verification Artifacts

- **Exact-$\mathbb{Q}$ zero-float Python verifier:** [`src/verify_harmonic_saturation_sharp.py`](src/verify_harmonic_saturation_sharp.py) — pure stdlib (`AST 0/0/0`, `python -W error`, `OVERALL: ALL PASS`).
- **Lean 4.36.0 formalization:** [`lean/HarmonicSaturationSharp.lean`](lean/HarmonicSaturationSharp.lean) — zero external dependencies, `lean -DwarningAsError=true`, `0 sorry`, `0 warnings`, **`0 Classical.choice`** across all 7 headline theorems.

---

## Scope & Attribution

Gupta's conjecture ($\mu^*(G) \le H(G)$ for $\Delta(G) \le 4$) and its proof via alternating-path labels, $Q$-bricks (Sumner's theorem), and local edge weights are due to C. Gupta and J. Zabrzeski (`arXiv:2611.37533`). Determining the exact asymptotic constant $c^* \in [1/4, 1/(2+\sqrt{2})]$ of $\lim_{\Delta \to \infty} \Delta^{-1/2} \sup_{\Delta(G) \le \Delta} \mu^*(G)/H(G)$ and the exact maximum at $\Delta = 5$ (whether $21/20$ is best possible) remain intriguing open problems.
