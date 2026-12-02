# Cycle #144 — On the APN Property of $x^{2^t-1}$ over $\mathbb{F}_{2^n}$ (`arXiv:2612.01066`): Reflection-Coupled Semiprime & Prime-Power Sharpening ($24{,}244 \to 15{,}409$, $-52.5\%$ Cases) & Exact $\mathbb{F}_{2^n}$ Kernel Certification

- **Source paper:** Kaimin Cheng & Jie Hu, *"On the APN property of $x^{2^t-1}$ over $\mathbb{F}_{2^n}$"*, `arXiv:2612.01066` (`math.NT`, settling the 2010 Blondeau–Canteaut–Charpin conjecture).
- **Contribution directory:** `contributions/2026-12-02_bcc_apn_conjecture_sharp/`
- **Verifier (`python -W error`, zero floats):** `src/verify_bcc_apn_conjecture_sharp.py` (`OVERALL: ALL PASS`, SHA-256 `355baaf3361463f4be04f067985f719116350a2d5fdf2bd117f7bfd3f5131ae3`, certificate in `certificates/bcc_apn_conjecture_sharp_cert.json`).
- **Lean 4.36.0 formalization (`-DwarningAsError=true`):** `lean/BccApnConjectureSharp.lean` (`20/20` theorems, `LEAN_EXIT=0`, `3.33s`, `0 sorry`, `0 warnings`, **`0 Classical.choice`**, `2` axiom-free + `2` `[propext]`-only).

---

## Key Sharpenings & Independent Certifications Beyond `arXiv:2612.01066`

### 1. Reflection-Coupled Semiprime Sharpening of Theorem 6.1 (`thm:finite`): Global Ceiling $24{,}244 \to 15{,}409$ & $52.5\%$ Case Cut
By Lemma 2.1, the reflection $t \mapsto n - t + 1$ preserves $M(n, t)$ and swaps allowed types $A \leftrightarrow B$ while fixing $C$ (Lean Theorem 1). Coupling this reflection with sign-aware weighted norms $L(w) = 24|r| + 18|s|$ for $w = (p v_\beta + \delta q v_\alpha)/3$ and the per-type lift thresholds of Proposition 6.3 ($42p+22$ for $\beta \in \{A, B\}$ vs $66p+22$ for $\beta = C$) reduces all 6 mixed-type semiprime pairs to 3 canonical pairs (Lean Theorems 6–11):

| Canonical Pair $(\alpha_p, \beta_q)$ | Paper Bound on $L(w)$ | Sharp Sign-Aware $L(w)$ | Sharp Exclusion (`w` & `prop:lift`) |
| :--- | :--- | :--- | :--- |
| $(B, A)$ | $\le 20p + 22q$ | $\le \max(14q + 4p, 20p + 2q) \le 14q + 8p$ | $(p-14)q > 8p+22$ or $q > 42p+22$ |
| $(B, C)$ | $\le 20p + 22q$ | $\le 14q + 10p$ | $(p-14)q > 10p+22$ or $q > 66p+22$ |
| $(C, B)$ | $\le 20p + 22q$ | **$\le 22q + 2p$** (`10×` tighter in $p$!) | $(p-22)q > 2p+22$ or $q > 42p+22$ |

- **Eliminates ALL semiprimes with $p \ge 29$** (paper only eliminated $p \ge 43$! Lean Theorem 9 proves $(p-22)q > 2p+22$ for all $25 \le p < q$).
- **Cuts $p \ge 23$ semiprimes by `32.7×` in normalized cases:** from **`109` pairs (`327` cases, $p \le 41, pq \le 11{,}017$)** down to **only `10` cases** ($p = 23$, $q \in \{29, 31, 37, 41, 43, 47, 53, 59, 61, 67\}$, type $(C, B)$ only, $pq \le 1{,}541$; Lean Theorem 10).
- **Drops global composite degree ceiling in Theorem 6.1** from **$24{,}244$** ($19 \cdot (66\cdot 19 + 22)$) to **$15{,}409$** ($19 \cdot 811$, since $p = 19$ with $(B, C)$ is killed for all $q \ge 43$ and $(C, B)$ has $q \le 42\cdot 19 + 22 = 820$, largest prime $811$; Lean Theorems 11 & 17).
- **Total normalized semiprime cases cut from `2,745` (`915` pairs) to `1,304` (`693` pairs) — `-52.5%`!**

### 2. Reflection-Coupled Prime-Power Sharpening (Proposition 6.6 / Table 1) & $n = 9q$ Tightening
- In Proposition 6.6 (`prop:power`), reflecting type $A \to B$ gives $L \le 18m + 21(p-1)$, and in type $C$ ($2t-1 = bm$), whenever the centered inverse $v$ with $bv \equiv -1 \pmod p$ is negative, reflecting $t \mapsto n-t+1$ sends $b \mapsto 2p-b$ and flips $v \mapsto -v > 0$, crushing the type-$C$ cost from $18m + 33(p-1)$ to **$18m + 15(p-1)$** (Lean Theorems 12–13).
- Consequently, $(p-18)p^{e-1} > 33p - 11$ sharpens to **$(p-18)p^{e-1} > 21p + 1$**, holding for ALL $p \ge 40$ at $e=2$ (Lean Theorem 14) and **eliminating $41^2 = 1681, 43^2 = 1849, 47^2 = 2209$** from Table 1 (`25 -> 22` prime powers).
- For $n = 9q$, types $A, B$ require only $3q > 42\cdot 3 + 22 = 148 \iff q \ge 50$ (Lean Theorem 16), eliminating $q \in \{53, 59, 61, 67, 71, 73\}$ in 2 of the 3 types.

### 3. Exact First-Principles $\mathbb{F}_{2^n}$ Frame Counts $M(n, t)$ & Kernel-Certified 3-Frames
- Zero-float binary-field verifier computes $M(n, t)$ exactly across ALL odd $n \in \{3, 5, 7, 9, 11\}$, confirming $M(n, t) = 0 \iff t \in \{2, (n+1)/2, n-1\}$, exact reflection symmetry $M(n, t) = M(n, n-t+1)$, and explicit 6-solution derivative witnesses for every forbidden pair in $n = 7, 9$.
- Lean 4.36.0 Theorems 19–20 certify directly inside the Lean kernel (`[propext]`-only, `0 Classical.choice`) explicit 3-frames in $\mathbb{F}_{2^7} = \mathbb{F}_2[x]/(x^7+x+1)$ ($t=3, c=1, \text{frame}=(2, 4, 16)$) and the first composite odd degree $\mathbb{F}_{2^9} = \mathbb{F}_2[x]/(x^9+x^4+1)$ ($t=3, c=29, \text{frame}=(28, 74, 140)$).
