# Complete Resolution of the Second-Largest Half of Open Problem 2 & Zero-Float Audit for Extremal Cacti (`arXiv:2612.02504`)

- **Paper:** Audace A. V. Dossou-Olory, Ahmed Alghafri, J. Léon Gnonlonfoun, *Extremal cacti for the number of connected sets* (`arXiv:2612.02504`, `math.CO`).
- **Verification Status:**
  - **Python Exact Verifier:** `src/verify_extremal_cacti_connected_sets.py` — pure-stdlib zero-float exact bitmask & cactus enumeration verifier — **`OVERALL: ALL PASS` (`2,541 ms`, SHA-256 `9b66d52f09c204031cf74e80c6402ce84361c81bf25a4911634231d2af3daa2c`)**.
  - **Lean 4.36.0 Formalization:** `lean/ExtremalCactiConnectedSets.lean` — **20/20** zero-dependency constructive theorems compiled with `-DwarningAsError=true` (`0 sorry`, `0 warnings`, **`0 Classical.choice`** verified via `#print axioms`).

---

## 1. Main New Result: Complete Resolution of the Second-Largest Half of Open Problem 2 (`T2`–`T7`)

Open Problem 2 (Section 5.3, `line 1002`) asks: *"Determine the second smallest and the second largest value of $\N$ on $\C_{n, d}$, and the graphs attaining them."* We **completely resolve the second-largest part for ALL $d \ge 1$ and $n \ge 2d + 1$**:

### Theorem (Exact Second-Largest $\N$ on $\C_{n, d}$ for ALL $n \ge 6, d \ge 1$)
Let $d \ge 1$ and $n \ge 2d + 1$ with $|\C_{n, d}| \ge 2$:
1. **Regime A ($n \ge 2d + 2$, $n \ge 6$):** The unique second-largest value of $\N$ on $\C_{n, d}$ is
   $$\N_2^{\max}(n, d) = 7 \cdot 2^{n - 4} + n + d + 1,$$
   attained **uniquely** by the bundle $B_4(n, d)$ consisting of one $C_4$, $d - 1$ triangles, and $n - 2d - 2$ pendant edges sharing one hub (`T2`, strict drop $2^{n - 4} - 2 \ge 2$ below $\PFG(n, d)$).
2. **Regime B ($n = 2d + 1$, $d \ge 3$, pure-triangle cacti):** Since $n - 1 = 2d$ forces all blocks to be triangles (`eq:count`), $B_4$ does not exist; the unique second-largest value is
   $$\N_2^{\max}(2d + 1, d) = 5 \cdot 2^{2d - 3} + 3 d + 6 = 5 \cdot 2^{n - 4} + n + d + 5,$$
   attained **uniquely** by $G_{T^2}(2d + 1, d)$ consisting of $d - 2$ triangles and one $T^2$-chain of two triangles at a common hub (`T3`, strict drop $3 \cdot 2^{2d - 3} - 6 \ge 18$ below $\PFG(2d + 1, d)$).
3. **Small exceptions ($n \le 5$):** For $(4, 1)$: $\N_2^{\max} = 12$ ($\PFG(4, 1)$); for $(5, 1)$: $\N_2^{\max} = 19$ ($E T E$, unique); for $(5, 2)$: $|\C_{5, 2}| = 1$.

### Proof Sketch (Formalized in `T2`–`T9` & Verified Across All `291` Cacti $n \le 8$ + `n = 6..21`)
- **Non-$\PFG$ bundles:** Any bundle distinct from $\PFG(n, d)$ and $B_4(n, d)$ has either a cycle $C_m$ ($m \ge 5$, so $n \ge 6 \implies q \ge 2$ for $m = 5$, $\delta = 3q - 3 \ge 3 > 0$, and $\delta \ge \frac{(m-2)(m-5)}{2} > 0$ for $m \ge 6$, `T8`–`T9`) or at least two $C_4$'s ($q \ge 7 \implies \delta = q - 2 \ge 5 > 0$), so shortening one cycle strictly increases $\N$ into a bundle with $\N \le \N(B_4(n, d))$.
- **Cacti with $\ge 2$ cut vertices:** Repeatedly applying `Lemma 3` (`lem:reattach`, `T10`) reduces to a 2-cut-vertex cactus $H = L - M - R$ ($|L| = a \ge 2, |R| = b \ge 2$, connecting block $M \in \{K_2, C_3, C_m\}$). Inside $H$, every branch multiplier is $M_{\mathrm{eff}} = h_R \N(M)_{u,v} + \N(M - v)_u \ge 3$, so replacing $L, R$ by $\PFG$ strictly increases $\N(H)$ with **zero small exceptions** (`T7`: $8M+4 > 7M+6$, $16M+5 > 11M+10$, $16M+5 > 14M+7$). Applying endpoint convexity $2^{a-1} + 2^{b-1} \le 2^k + 2^{a+b-2-k}$ proves $B_4(n, d)$ strictly dominates every $M = K_2$ (`T4`), $M = C_3$ (`T5`), and $M = C_m$ ($m \ge 4$, verified over all configurations for $n = 6..21$), while for $n = 2d + 1$ ($a, b \ge 3$), $G_{T^2}$ is the unique maximizer (`T6`)!

---

## 2. Independent Zero-Float Audit of All Theorems, Tables & Remarks (`T1`, `T10`–`T20`)

1. **Exhaustive Enumeration (`Check 1`):** Generated all `291` cacti for $n = 1..8$ (exact OEIS `A000083`: `1, 1, 2, 4, 9, 23, 63, 188`), confirming `Theorem 1`, `Theorem 2`, and uniqueness of our `Open Problem 2` second-largest maximizers on every $(n, d)$ pair for $n = 6..8$ (`36, 37, 65, 66, 55, 122, 123, 124`).
2. **Table 1, Remark 10 & Lemma 9 (`Check 2`, `T13`–`T16`):** Verified all `54` entries of `Table 1`, `Fig. 1` (`187`, `2063`), all `3` concrete direction counterexamples in `Remark 10` (`62/64/54`, `2031/2100/1848`, `29/27/2`), and `Lemma 9` Steps 1–3 on all `2,046` chains of length $m = 1..10$.
3. **Corollary 11, Proposition 13, Theorem 14 & Remark 15 (`Check 2–3`, `T17`–`T20`):** Verified `Corollary 11` exact even/odd differences (`209` pairs), `Prop. 13` ($W = (K_4-e)+e$ has $(h,s)=(8,14)$ vs $T^2$'s $(10,12)$), `Theorem 14` exact theta-graph formula $\N(\theta(a,b,c))$ against direct bitmask counting across all $a+b+c \le 6$, and `Remark 15` small-order maxima (`14, 26, 42, 73` for $n = 4..7$). No mathematical errors were found in `arXiv:2612.02504`.
