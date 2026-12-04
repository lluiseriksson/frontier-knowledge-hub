# Complete Proof of Open Problem 5 (Differential Spectrum of $x^{-1} + ax^5$) & Exact Kloosterman Spectrum of $x^{-1} + bx^3$ (`arXiv:2612.04615`)

- **Source Paper:** Marco Calderini, *On the Differential 4-Uniformity of Polynomial Perturbations of the Inverse Function*, `arXiv:2612.04615` (`math.NT` / `cs.CR`, Dec 2026).
- **Date:** 2026-12-04 (MSI `knowledge-scout`, Cycle #264)
- **Verification Artifacts:**
  - Pure-stdlib zero-float exact verifier: [verify_inverse_perturbation_diff4.py](src/verify_inverse_perturbation_diff4.py) (`python -W error`, `OVERALL: ALL PASS`, `elapsed_ms = 208`, SHA-256 `3c43d27afe6a7a2d366bf9815e89d3a4ddc03f41d14f7ad461830318bb9ced01`).
  - Deterministic certificate: [inverse_perturbation_diff4_cert.json](certificates/inverse_perturbation_diff4_cert.json).
  - Constructive Lean 4.36.0 proof: [InversePerturbationDiff4.lean](lean/InversePerturbationDiff4.lean) (`20/20` theorems, zero external imports, `-DwarningAsError=true`, `0 sorry`, `0 warnings`, **`0 Classical.choice`** verified via `#print axioms`).

---

## 1. Main New Results

### Theorem 1 (Complete Bijective Proof of Open Problem 5 / Remark 7.5 Conjecture)
In Remark 7.5 (lines 565–571) and Open Problem 5 (line 693) of `arXiv:2612.04615`, Calderini conjectured from computations on $m \in \{3, 5, 7, 9\}$ that for all odd $m \ge 3$ and $a \in \mathbb{F}_{2^m}^*$, the differential spectrum of $f_a(x) = x^{2^m - 2} + ax^5$ over $\mathbb{F}_q^* \times \mathbb{F}_q$ is
$$\omega_4 = 2^{m-2}(2^{m-1} - 1), \qquad \omega_2 = 2^{2m-2}, \qquad \omega_0 = 2^{m-2}(5 \cdot 2^{m-1} - 3),$$
and asked for a proof. We give a **complete, elementary bijective proof for all odd $m \ge 3$**:

1. By Proposition 7.4(1), since $\gcd(6, 2^m - 1) = 1$ for odd $m$, every $f_a$ ($a \in \mathbb{F}_q^*$) is linearly equivalent to $f_1(x) = x^{q-2} + x^5$, and the map $\alpha \mapsto c := \alpha^{-6}$ is a **bijection** $\mathbb{F}_q^* \to \mathbb{F}_q^*$.
2. Let $S_0 = \{s \in \mathbb{F}_q^* : \Tr(s) = 0\}$, so $|S_0| = 2^{m-1} - 1$. For fixed $\alpha \in \mathbb{F}_q^*$, Corollary 7.2 and eq. (7.3) show that for any $\gamma \in \mathbb{F}_q$ ($u := \gamma/\alpha^4$), the number of solutions $N(\alpha, \gamma)$ equals $2 \cdot \#\{s \in S_0 : \phi_c(s) = u\} + 2[\gamma = \alpha^{-2}]$, where $\phi_c(s) := s^2 + s + c/s$.
3. **Non-special 4-solution pairs ($\gamma \ne \alpha^{-2}$, i.e. $u \ne c$):** By Theorem 7.3, $\delta(f_1) = 4$, so $N(\alpha, \gamma) = 4$ iff $\phi_c(s_1) = \phi_c(s_2) = u$ for two distinct $s_1 \ne s_2 \in S_0$ (three distinct roots in $S_0$ are impossible since $s_1 + s_2 + s_3 = 1$ contradicts $\Tr(1) = 1$). Clearing denominators and cancelling $s_1 + s_2 \ne 0$ gives
   $$\phi_c(s_1) = \phi_c(s_2) \iff s_1 + s_2 + 1 = \frac{c}{s_1 s_2} \iff c = s_1 s_2 (s_1 + s_2 + 1).$$
   For **every** unordered pair $\{s_1, s_2\} \subset S_0$, $\Tr(s_1 + s_2 + 1) = 0 + 0 + 1 = 1$, so $s_1 + s_2 + 1 \ne 0$ and $c = s_1 s_2 (s_1 + s_2 + 1) \in \mathbb{F}_q^*$ is **uniquely determined** (hence $\alpha = c^{-1/6}$ and $\gamma = \alpha^4 \phi_c(s_1)$ are uniquely determined). Moreover $\gamma \ne \alpha^{-2}$, because at $u = c$ the cubic $(s + 1)(s^2 + c) = 0$ has at most one root ($\sqrt{c}$) in $S_0$. Thus non-special 4-solution pairs are in **bijection** with $\binom{S_0}{2}$, giving $\binom{2^{m-1}-1}{2}$ pairs!
4. **Special 4-solution pairs ($\gamma = \alpha^{-2}$):** $N(\alpha, \alpha^{-2}) = 4 \iff \Tr(\sqrt{c}) = \Tr(c) = 0$, which by bijectivity of $\alpha \mapsto c$ occurs for exactly $|S_0| = 2^{m-1} - 1$ values of $\alpha$.
5. **Summing:**
   $$\omega_4 = \binom{2^{m-1}-1}{2} + (2^{m-1}-1) = 2^{m-2}(2^{m-1} - 1).$$
   Since $N(\alpha, \beta) \in \{0, 2, 4\}$ and $2\omega_2 + 4\omega_4 = q(q - 1)$, we obtain $\omega_2 = 2^{2m-2}$ and $\omega_0 = q(q-1) - \omega_2 - \omega_4 = 2^{m-2}(5 \cdot 2^{m-1} - 3)$. $\square$

---

### Theorem 2 (NEW Exact Kloosterman Differential Spectrum of $f_b(x) = x^{q-2} + bx^3$ for ALL $m \ge 3$)
Extending Theorem 7.1 (`arXiv:2612.04615`), let $q = 2^m$ ($m \ge 3$), $\epsilon = (-1)^m$, and $\mathcal{K} = \sum_{z \in \mathbb{F}_q^*} (-1)^{\Tr(z + 1/z)}$ be the binary Kloosterman sum. Then for every $b \in \mathbb{F}_q^*$, the **complete differential spectrum** of $f_b(x) = x^{q-2} + bx^3$ is unified across both even and odd $m$ by:
$$\omega_6 = \frac{q - 5 - 2\epsilon + \mathcal{K}}{8}, \qquad \omega_4 = \frac{q^2 - 5q + 11 + 2\epsilon - 3\mathcal{K}}{8},$$
$$\omega_2 = \frac{2q^2 + 3q - 7 + 2\epsilon + 3\mathcal{K}}{8}, \qquad \omega_0 = \frac{5q^2 - 7q + 1 - 2\epsilon - \mathcal{K}}{8}.$$
**Proof:** From Theorem 7.1, each unordered pair $\{v, v+1\} \subset \mathbb{F}_q \setminus \mathbb{F}_2$ with $\Tr(1/v) = \Tr(1/(v+1)) = 0$ determines a unique $\alpha = (v(v+1))^{1/4}$ with $N(\alpha, \alpha^{-2}) = 6$, so $\omega_6 = N/2$. For non-special $\gamma \ne \alpha^{-2}$, $N(\alpha, \gamma) = 4$ iff $\gamma = w + w^{-1}$ ($w \ne 1$, $(q-2)/2$ unordered pairs $\{w, w^{-1}\}$) and $t = \alpha^{-2} \in \mathbb{F}_q^* \setminus \{w + w^{-1}\}$ lies in the codimension-$2$ kernel $\{t \in \mathbb{F}_q : \Tr(wt) = \Tr(w^{-1}t) = 0\}$ of size $q/4$, giving $\frac{q-2}{2}(\frac{q}{4} - 1) - \omega_6$ pairs. Special $\gamma = \alpha^{-2}$ pairs with $N(\alpha, \alpha^{-2}) = 4$ correspond bijectively to $\{v \notin \mathbb{F}_2 : \Tr(1/v) = 0, \Tr(1/(v+1)) = 1\}$, whose count is $\frac{q - 3 - \epsilon}{2} - N$. Adding gives $\omega_4$, and $\sum N = q(q-1)$ determines $\omega_2$ and $\omega_0$. As an immediate corollary, integrality of $\omega_6$ recovers $\mathcal{K} \equiv 5 + 2(-1)^m \pmod 8$ for all $m \ge 3$! $\square$

---

## 2. Complete Exact Verification (`verify_inverse_perturbation_diff4.py` & `InversePerturbationDiff4.lean`)

- **Check 1:** Verified Open Problem 5's exact spectrum directly on $\mathbb{F}_{2^m}$ for $m \in \{3, 5, 7, 9\}$ (at $m=9$: $\omega_0 = 163{,}456, \omega_2 = 65{,}536, \omega_4 = 32{,}640$) AND verified our explicit bijection $\binom{S_0}{2} \to (\alpha, \gamma)$ on $m = 3, 5, 7$.
- **Check 2:** Verified all 4 closed-form Kloosterman spectrum formulas for $x^{q-2} + x^3$ and $\mathcal{K} \equiv 5 + 2(-1)^m \pmod 8$ across ALL $m = 3, 4, 5, 6, 7, 8$ ($\mathcal{K} = -5, -1, 11, -9, -13, 31$).
- **Check 3:** Verified Proposition 7.4(3)'s explicit EA-equivalence $(x^{14}+x^5+x^8)\circ L = L \circ x^{14}$ on $\mathbb{F}_{16}$, cube characterization (`5` cubes $\delta=4$, `10` non-cubes $\delta=6$), and Table 2 for $m = 4, 5, 6$ (`(14,1), (16,15), (26,37)`).
- **Check 4:** Verified all `10` columns of Table 1 in exact integer arithmetic (`2^{3m} > 8000 D^{13}`), plus `20` odd-exponent and `18` even-exponent entries of Section 8.
- **Check 5:** Verified Leander–Rodier identity (4.1) on all `28,861` valid triples of $\mathbb{F}_{32}$ and Theorem 7.6's conic parametrization on `922` cubic-surface points over $\mathbb{F}_{32}$.
- **Lean 4.36.0 (`20/20`, `0 sorry`, `0 Classical.choice`, `7` axiom-free):** Formalizes `T1`–`T5` (Open Problem 5 bijection, $\omega_4, \omega_2, \omega_0$ exact identities, $\gcd(6, 2^{2k+1}-1)=1$, odd-m trace obstruction), `T6`–`T9` (Kloosterman $x^{-1}+x^3$ spectrum sum identities, $\omega_4$ derivation, $\mathcal{K} \equiv 5 + 2\epsilon \pmod 8$), and `T10`–`T20` (Weil positivity bounds for Theorems 7.1, 7.3, 7.6, Cafure–Matera Theorem A, degree bound $D < d^2$, Table 1 & Table 2 exact arithmetic).
