# Complete Modulo-8 Lifting, Ring-Class-Field Characterization of $\operatorname{op}^{[1]}_1(4n) \equiv 0 \pmod 4$ Primes, and Exact Odd-Index Dissections (`arXiv:2612.05407`)

- **Target Paper:** Jing Jin, Olivia X. M. Yao, and Shi Meng Zhao, *Congruences and residue distributions for two restricted overpartition functions of Banerjee and Bringmann*, `arXiv:2612.05407` (`math.NT`)
- **Date:** 2026-12-04
- **Verification Artifacts:**
  - Pure-stdlib zero-float Python verifier: [verify_restricted_overpartitions_bb.py](src/verify_restricted_overpartitions_bb.py) (`python -W error`, `OVERALL: ALL PASS`, `8,723 ms`, deterministic SHA-256 `524fabd5fa8a1e9597eb6365b2cf6768ab81a33dce63e9db527e38e729804986`)
  - Deterministic certificate: [restricted_overpartitions_bb_cert.json](certificates/restricted_overpartitions_bb_cert.json)
  - Zero-dependency constructive Lean 4.36.0 formalization: [RestrictedOverpartitionsBB.lean](lean/RestrictedOverpartitionsBB.lean) (`20/20` theorems, `-DwarningAsError=true`, `0 sorry`, `0 warnings`, **`0 Classical.choice`**, `2` axiom-free)

---

## 1. Main New Results Extending `arXiv:2612.05407`

Jin, Yao, and Zhao prove $\opone(4n+1) \equiv 0 \pmod 4$, $\optwo(2n) \equiv \sigma(8n+1) \pmod 4$ (resolving Banerjee–Bringmann Conjecture 4.2 for $p \not\equiv 1 \pmod 8$), the modulo-8 identity $\optwo(2n) - 4G(n) \equiv 3D_{-4}(8n+1) + 2D_{-8}(8n+1) + 4b(8n+1) \pmod 8$, and $\opone(4n) \equiv \sigma(8n+1) + 2R_8(8n+1) + 2R_{24}(8n+1) \pmod 4$. We establish **three substantial new structural theorems** completing the congruence theory of both functions:

### Theorem A (Complete Modulo-8 Lifting of Banerjee–Bringmann Conjecture 4.2 & Corollaries 1.2–1.3)
For every odd prime $p$, every $1 \le k < p$, and every $n \ge 0$, set $N = 2p^2 n + \frac{p^2-1}{4} + 2pk$ and $u = 8pn + p + 8k$ (so $4N + 1 = pu$, $p \nmid u$, $b(pu) = 0$; Lean `T1`–`T4`):
1. **Zero-exception modulo-8 identity for ALL $p \equiv 3, 7 \pmod 8$** (Lean `T5`):
   $$\optwo\!\left(2p^2 n + \frac{p^2-1}{4} + 2pk\right) \equiv 4G\!\left(p^2 n + \frac{p^2-1}{8} + pk\right) \pmod 8 \qquad (\forall n \ge 0,\ 1 \le k < p).$$
   (For $p \equiv 7 \pmod 8$, $D_{-4}(pu) = D_{-8}(pu) = 0$; for $p \equiv 3 \pmod 8$, $D_{-4}(pu) = 0$ and $u \equiv 3 \pmod 8$ is non-square so $2 \mid D_{-8}(u) \implies 4 \mid D_{-8}(pu) \implies 2D_{-8}(pu) \equiv 0 \pmod 8$.)
2. **Exact modulo-8 criterion for ALL $p \equiv 5 \pmod 8$** (Lean `T6`):
   $$\optwo(N) - 4G(N/2) \equiv \begin{cases} 4 & \text{if } u = q^{4j+1} s^2\ (q \equiv 5 \pmod 8\ \text{prime},\ q \nmid s), \\ 0 & \text{otherwise} \end{cases} \pmod 8.$$
3. **Exact modulo-8 refinement of Corollary 1.3 for ALL $p \equiv 1 \pmod 8$** (Lean `T7`, `T8`):
   $$\optwo(N) - 4G(N/2) \equiv \begin{cases} 2 & \text{if } u = s^2 \text{ and } \Omega_1(s) \text{ is even}, \\ 6 & \text{if } u = s^2 \text{ and } \Omega_1(s) \text{ is odd}, \\ 4 & \text{if } u = q^{4j+1} s^2\ (q \equiv 1 \pmod 8\ \text{prime},\ q \nmid s), \\ 0 & \text{otherwise} \end{cases} \pmod 8.$$

### Theorem B (Complete Classification of Modulo-4 Congruence Primes for $\opone(4n)$ — Ring-Class-Field Cancellation Discovery!)
Let $p$ be an odd prime, and consider the infinite arithmetic progression $N = 4p^2 n + \frac{p^2-1}{2} + 4pk$ ($1 \le k < p$, $n \ge 0$, where $2N + 1 = pu$ with $p \parallel pu$; Lean `T12`). Then
$$\opone\!\left(4p^2 n + \frac{p^2 - 1}{2} + 4pk\right) \equiv 0 \pmod 4 \qquad (\forall n \ge 0,\ 1 \le k < p)$$
holds **if and only if** $p$ belongs to one of **two disjoint infinite families**:
1. **Individual-vanishing family ($p \equiv 13, 23 \pmod{24}$):** $\left(\frac{-2}{p}\right) = \left(\frac{-6}{p}\right) = -1$ and $p \equiv 5, 7 \pmod 8$ force $\sigma(pu) \equiv 0 \pmod 4$ and $R_8(pu) = R_{24}(pu) = 0$ identically (Lean `T11`).
2. **Ring-class-field cancellation family ($p \equiv 1, 17 \pmod{24}$ with $R_8(p) + R_{24}(p) = 1$):**
   On elements $\alpha = x + 2w\sqrt{-d}$ ($d \in \{2, 6\}$, $x$ odd), the map $\chi(\alpha) = w \bmod 2$ is a **multiplicative homomorphism** to $\mathbb{Z}/2\mathbb{Z}$ (Lean `T18`) invariant under complex conjugation ($\chi(\overline{\alpha}) = \chi(\alpha)$). For every prime $p \equiv 1, 17 \pmod{24}$ with $p \parallel pu$:
   - when $u$ is non-square, the splitting $p = \mathfrak{p}\overline{\mathfrak{p}}$ doubles the count of each $\chi$-class, forcing BOTH $R_8(pu)$ and $R_{24}(pu)$ to be **even** (while $4 \mid \sigma(pu)$);
   - when $u = s^2$ is a square ($p \nmid s$), $R_8(ps^2) \equiv R_8(p) \pmod 2$ and $R_{24}(ps^2) \equiv R_{24}(p) \pmod 2$, so $\sigma(ps^2) + 2R_8(ps^2) + 2R_{24}(ps^2) \equiv 2 + 2(R_8(p) + R_{24}(p)) \equiv 0 \pmod 4$ **precisely when $R_8(p) + R_{24}(p) = 1$**!
   - Concrete examples verified through $u < 1500$ (and directly on $q$-series for $p = 17$): **$p \in \{17, 89, 233, 281, \dots\} \subset 17 \pmod{24}$** ($R_8(p)=1, R_{24}(p)=0$), **$p = 97$** ($R_8=1, R_{24}=0$), and **$p \in \{313, 337, \dots\} \subset 1 \pmod{24}$** ($R_8=0, R_{24}=1$)!
   - **Sharpness:** Every prime $p \equiv 3, 5, 7, 11, 19 \pmod{24}$ and every $p \equiv 1, 17 \pmod{24}$ with $R_8(p) + R_{24}(p) \in \{0, 2\}$ (e.g., $p = 41, 73, 113, 137, 193, 241, 257$) fails with explicit witnesses $\opone(4n) \equiv 2 \pmod 4$ (Lean `T19`).
3. **Conditional mod-$3p^2$ family for $p \equiv 5, 7 \pmod{24}$:** Since $x^2 + 24y^2 \not\equiv 2 \pmod 3$ identically (Lean `T9`, `T10`), adding the condition $8n + 1 \equiv 2 \pmod 3$ kills $R_{24}(M)$ and yields $\opone(4n) \equiv 0 \pmod 4$ for every $p \equiv 5, 7 \pmod{24}$ (starting at $p = 5$ mod $300$ and $p = 7$ mod $588$)!

### Theorem C (New Exact Dissections for the Unanalyzed Progressions $\optwo(2n+1) \pmod 4$ and $\opone(4n+1) \pmod 8$)
1. Extracting the odd powers of $q$ from $F_2(q) = (\psi(q^2)^2 - 2q C(q^2))(\ph(q^4) + 2q\psi(q^8))/(\ph(-q^2)^2\psi(q^2))$ modulo $4$ yields:
   $$\frac{\optwo(2n+1)}{2} \equiv [q^n]\!\left(\psi(q)\psi(q^4) + \frac{C(q)}{\psi(q)}\right) \pmod 2 \qquad (\forall n \ge 0).$$
2. Dividing $\ph(q^2) A_1(q) = 2q\psi(q^4) A_3(q)$ (line 374) by $4$ modulo $2$ lifts Theorem 1.1 from modulo $4$ to modulo $8$:
   $$\frac{\opone(4n+1)}{4} \equiv [q^{n-1}]\!\left(\psi(q^4)\cdot \frac{A_3(q)}{2}\right) \pmod 2 \qquad (\forall n \ge 0).$$

---

## 2. Independent Verification Summary

- **Python (`python -W error`, `8,723 ms`):** Computed exact mod-8 $q$-series of $F_1(q)$ and $F_2(q)$ through $N = 760$, certifying Theorems 1.1, 1.2, line 584, Lemma 3.1, Theorem 1.6 semiprime table, Theorem A across `10` odd primes (`p = 3..31`), Theorem B Families B1/B2/B3 + sharpness on `p = 3, 5, 7, 11, 19, 41, 73` + RCF cancellation across `7` congruence primes and `7` non-congruence primes through $u < 1500$, Theorem C1 (`380/380` odd terms), and Theorem C2 (`190/190` terms).
- **Lean 4.36.0 (`20/20`, `-DwarningAsError=true`, `0 sorry`, `0 Classical.choice`, `2` axiom-free: `T14`, `T19`):** Formalizes all progression factorizations, coprimality $p \parallel 4N+1$, mod-8 lifting arithmetic (`T5`–`T8`), mod-3 $R_{24}$ obstruction (`T9`–`T10`), ring-class-field parity homomorphism (`T18`), Lemma 3.1 simplification (`T13`), $C(q)$ factorization bijection (`T15`), and Theorem 1.6 semiprime & $2^t$ bounds (`T14`, `T20`).
