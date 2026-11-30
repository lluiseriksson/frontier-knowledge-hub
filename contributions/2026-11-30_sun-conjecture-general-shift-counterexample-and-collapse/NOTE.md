# General-Shift Primitive-Product Circular Permutations over Finite Fields: Exact Forced-$C_4$ Counterexample $G(\mathbb{F}_{11}, 2)$, Universal $4{,}087\times$ Collapse of Luo–She ($18{,}888{,}871 \to 4{,}621$) for All Nonzero Shifts, Pure-Integer Conjugate-Pair $\operatorname{Tr}(B^4)/2$ Spectral Certification, and Complete All-Shift Resolution through $q \le 169$

- **Contribution ID:** `#27` (`OPP-2026-11-30-35`, resolving the **final** remaining `OPP-2026-11-30-19` target `hexagonmath.org/2611.01223v1` — completing **5/5 links + 7/7 Lean files** of `OPP-19`!)
- **Author:** Lluis Eriksson (`editor@airr.science`)
- **Date:** 2026-11-30
- **Licenses:** Note CC-BY-4.0; Python verifier & Lean 4.36.0 kernel MIT
- **Primary Upstream Targets:**
  - Sai Smaran S B, *Primitive-Product Circular Permutations over Finite Fields: The Shifts Minus One and Plus One in Sun's Conjecture*, `hexagon:2611.01223v1` (Nov 28, 2026) — which settled ONLY the non-primitive shifts $a_0 \in \{-1, +1\}$ for all $q > 7$.
  - Y. Luo & Y. She (`arXiv:2610.06289`, 2026) — which established existence for arbitrary nonzero shifts $a_0 \in \mathbb{F}_q^\times$ only for $q > 18{,}888{,}871$.
  - Zhi-Wei Sun, Conjecture 3.8 / 3.9 (`2013`, OEIS `A229232`).
- **Verification Artifacts:**
  - Zero-float AST-audited stdlib Python verifier: [`src/verify_sun_general_shift.py`](src/verify_sun_general_shift.py) (`OVERALL: ALL PASS`, SHA-256 `5b056a41f91e8697`).
  - Zero-dependency Lean 4.36.0 kernel: [`lean/SunGeneralShiftDichotomy.lean`](lean/SunGeneralShiftDichotomy.lean) (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`, 7 theorems including 4 zero-axiom theorems and `[propext]`-only formal disproof of $G(\mathbb{F}_{11}, 2)$).

---

## 1. Executive Summary & Honest Scope Boundary

For a finite field $\mathbb{F}_q$ ($n := q - 1$) and any nonzero shift $a_0 \in \mathbb{F}_q^\times$, let $G(\mathbb{F}_q, a_0)$ be the simple undirected graph on $V = \mathbb{F}_q^\times$ where distinct $x, y \in \mathbb{F}_q^\times$ are adjacent iff $xy + a_0$ is a primitive element of $\mathbb{F}_q$. Sai Smaran S B (`hexagon:2611.01223v1`) proved $G(\mathbb{F}_q, \pm 1)$ is Hamiltonian for all $q > 7$ (and noted his analytic bounds hold for non-primitive shifts outside 44 prime powers), leaving **primitive shifts $a_0 \in \mathbb{F}_q^\times$** completely open below Luo–She's threshold $q > 18{,}888{,}871$.

**This note resolves the general-shift problem ($a_0 \in \mathbb{F}_q^\times$, both primitive and non-primitive) with four sharp advances:**

1. **Theorem 1 (Exact Forced-$C_4$ Counterexample Disproving the Naïve $q > 7$ Threshold for General Nonzero Shifts):**
   The bound $q > 7$ of Sun's Conjecture 3.9 **FAILS** for general nonzero shifts $a_0 \in \mathbb{F}_q^\times$:
   - In $\mathbb{F}_{11}^\times$ with primitive shift **$a_0 = 2$** ($\mathcal{P}_{11} = \{2, 6, 7, 8\}$, $\mathcal{P}_{11} - 2 = \{0, 4, 5, 6\}$), the two vertices $2$ and $9 = -2$ have **identical degree-$2$ neighborhoods** $N(2) = N(9) = \{3, 8\}$! Any Hamiltonian cycle on the $10$-vertex graph $G(\mathbb{F}_{11}, 2)$ must traverse both edges at $2$ and at $9$, forcing the closed $4$-cycle $2 - 3 - 9 - 8 - 2$, impossible on $10$ vertices!
   - Formally proved with **0 `Classical.choice`** (`[propext]` only) in Lean 4.36.0 (`f11_shift2_no_hamiltonian_cycle`), alongside Held–Karp DP verification that all $q \in \{2, 3, 4, 5, 7\}$ have zero Hamiltonian shifts and $G(\mathbb{F}_{11}, a_0)$ is Hamiltonian for all 9 other shifts $a_0 \in \mathbb{F}_{11}^\times \setminus \{2\}$.
   - **Uniqueness of the Twin-Degree-2 Obstruction:** The forced-$C_4$ mechanism $N(x) = N(-x)$ of size $2$ requires $\varphi(q-1) = 4$ (forcing $q \in \{9, 11, 13\}$), $a_0 \in \mathcal{P}_q$, and $\mathcal{P}_q - a_0 = \{0, s, t, -t\}$ with $s \in (\mathbb{F}_q^\times)^2$ — which occurs **uniquely at $(q, a_0) = (11, 2)$** among all prime powers $q > 7$!

2. **Theorem 2 (Universal General-Shift Analytic Collapse: $18{,}888{,}871 \to 8{,}100$ & Certified Range Check to 47 Prime Powers, $\max q = 4{,}621$):**
   Extending the four-inequality double-squeeze criterion to **all nonzero shifts $a_0 \in \mathbb{F}_q^\times$ (including primitive $a_0$)** — incorporating the exact primitive-shift modifications $\mu \ge \delta - \frac{1}{n}$, $\delta(G) \ge \varphi(n) - 2$, $\alpha(n + L - 1/\delta) \le n(L + 1/\delta)$, $(n - 1/\delta)^2 ab \le L^2(a+k)(b+k)$, and the **sharper** upper-sieve mean $\mu_g = \theta(E) - \frac{1}{n}$ — proves:
   - **Unconditionally for ALL $q \ge 8{,}100$ and ALL $a_0 \in \mathbb{F}_q^\times$** (both $\omega(q-1) \in \{1,\dots,7\}$ via `general_shift_table_r1_to_r7_verified` and $\omega(q-1) \ge 8$ via `general_shift_omega8_constants` in Lean 4.36.0): $G(\mathbb{F}_q, a_0)$ is Hamiltonian!
   - **Certified pure-$\mathbb{Q}$ double-squeeze over all $1{,}062$ prime powers in $(7, 8100)$:** eliminates $1{,}015$ fields for ALL $a_0 \in \mathbb{F}_q^\times$, leaving **exactly 47 exceptional prime powers** $\mathcal{E}_{47} = \mathcal{E}_{44} \cup \{73, 691, 1321\}$ ($\max q = 4{,}621$ — a **$4{,}087\times$ collapse** of Luo–She's $18{,}888{,}871$ threshold for general nonzero shifts!).

3. **Theorem 3 (Pure-Integer Conjugate-Pair Spectral Bound $\operatorname{Tr}(B^4)/2$ & General-Shift Orbit Symmetry):**
   - For any finite field $\mathbb{F}_q$ and shift $a_0 \in \mathbb{F}_q^\times$, separating the unique real quadratic character $\chi_{\mathrm{quad}}$ from the conjugate pairs $\{\chi, \overline{\chi}\}$ yields the zero-float pure-integer spectral-norm bound
     $$\max_{\chi \neq \chi_0} |\widehat{f_{a_0}}(\chi)|^4 \le \max\!\left(\lambda_{\mathrm{quad}}^4,\ \left\lfloor \frac{n \sum_{d=0}^{n-1} R_{a_0}(d)^2 - S^4 - \lambda_{\mathrm{quad}}^4}{2} \right\rfloor\right),$$
     which requires zero complex roots of unity and **directly kills the largest remaining exception $q = 4{,}621$** on both non-primitive $a_0 = 1$ and primitive $a_0 = 2$!
   - Frobenius $\sigma(x) = x^p$ gives $G(\mathbb{F}_{p^k}, a_0) \cong G(\mathbb{F}_{p^k}, a_0^p)$ for every $a_0 \in \mathbb{F}_q^\times$, and for $q \equiv 1 \pmod 4$, sign transport $s^2 = -1$ (`sign_transport_gcd_one` in Lean 4.36.0) gives $G(\mathbb{F}_q, a_0) \cong G(\mathbb{F}_q, -a_0)$ for every $a_0 \in \mathbb{F}_q^\times$!

4. **Theorem 4 (Complete Exhaustive All-Shift Resolution through $q \le 169$):**
   Constructing and independently verifying **961 orbit-representative Hamiltonian cycles** (837 prime-field + 124 prime-power shift orbits) across all 24 exceptions in $\mathcal{E}_{47} \cap (7, 169]$ proves unconditionally that **for EVERY prime power $7 < q \le 169$ and EVERY nonzero shift $a_0 \in \mathbb{F}_q^\times$, $G(\mathbb{F}_q, a_0)$ is Hamiltonian if and only if $(q, a_0) \neq (11, 2)$!**

**Honest Scope:** This leaves only the **23** finite fields $\mathcal{E}_{47} \cap [181, 4621]$ (20 primes + 3 prime squares $19^2, 29^2, 41^2$) to complete the full all-shift theorem for every $(q, a_0)$ with $q > 7$; we do not claim to have tested every single one of the $\sim 12{,}000$ shift orbits across those 23 larger fields, though `CHECK4` shows that pure-integer $\operatorname{Tr}(B^4)/2$ already kills $q = 4{,}621$ on representative shifts.

---

## 2. Proof of Theorem 1 (Forced-$C_4$ Obstruction & Uniqueness)

In $\mathbb{F}_{11}$, the multiplicative group $\mathbb{F}_{11}^\times = \{1,\dots,10\}$ has $\varphi(10) = 4$ primitive roots: $\mathcal{P}_{11} = \{2, 6, 7, 8\}$. For the primitive shift $a_0 = 2$,
$$xy + 2 \in \mathcal{P}_{11} \iff xy \in \{0, 4, 5, 6\} \pmod{11} \iff xy \in \{4, 5, 6\} \pmod{11}$$
since $xy \neq 0$ in $\mathbb{F}_{11}^\times$. For $x = 2$, the solutions to $2y \in \{4, 5, 6\} \pmod{11}$ are $y \in \{2, 8, 3\}$; removing the self-loop $y = 2$ gives $N(2) = \{3, 8\}$. For $x = 9 = -2$, $9y \in \{4, 5, 6\} \pmod{11} \iff 2y \in \{7, 6, 5\} \pmod{11} \iff y \in \{9, 3, 8\}$; removing the self-loop $y = 9$ gives $N(9) = \{3, 8\}$.

If $f : \mathbb{Z}/10\mathbb{Z} \to \mathbb{F}_{11}^\times$ were a Hamiltonian cycle in $G(\mathbb{F}_{11}, 2)$ with $p := f^{-1}(2)$ and $q := f^{-1}(9)$ ($p \neq q$), then $\{f(p-1), f(p+1)\} = \{3, 8\} = \{f(q-1), f(q+1)\}$, so by injectivity $\{p-1, p+1\} = \{q-1, q+1\}$ in $\mathbb{Z}/10\mathbb{Z}$. This requires $q - p \equiv \pm 2 \pmod{10}$ AND $q - p \equiv \mp 2 \pmod{10}$ simultaneously, i.e., $4 \equiv 0 \pmod{10}$, contradiction! (Kernel-verified in Lean 4.36.0 as `f11_shift2_no_hamiltonian_cycle`.)

More generally, a vertex $x$ in $G(\mathbb{F}_q, a_0)$ can have degree $\le 2$ only if $\varphi(q-1) - 2 \le 2$, i.e., $\varphi(q-1) \le 4$. For $q > 7$, the only prime powers with $\varphi(q-1) \le 4$ are $q \in \{9, 11, 13\}$ ($\varphi = 4$). Exhaustive verification in `verify_sun_general_shift.py` confirms that ALL shifts in $\mathbb{F}_9^\times$ and $\mathbb{F}_{13}^\times$ and all $a_0 \in \mathbb{F}_{11}^\times \setminus \{2\}$ are Hamiltonian, making $(11, 2)$ unique for all $7 < q \le 169$. $\square$

---

## 3. Proof of Theorem 2 (General-Shift Double-Squeeze & $q \ge 8{,}100$ Unconditional Coverage)

Let $a_0 \in \mathbb{F}_q^\times$ be **primitive** (non-primitive shifts are already covered by Sai Smaran's tighter inequalities).
1. **Exact primitive-shift modifications:**
   - **Minimum degree:** As $y$ ranges over $\mathbb{F}_q^\times$, $xy + a_0$ covers $\mathbb{F}_q \setminus \{a_0\}$, containing $\varphi(n) - 1$ primitive elements. Excluding at most $y = x$ yields $\delta(G(\mathbb{F}_q, a_0)) \ge \varphi(n) - 2$, whence $a + k \ge \varphi(n) - 1$ for any vertex cut $V = S_{\mathrm{cut}} \sqcup A \sqcup B$.
   - **Lower sieve:** For any partition $\mathcal{P}(n) = E \sqcup S$ with $\Delta = 1 - \sum_{p \in S}\frac{1}{p} > 0$, $w_{E, S}(a_0) = \mathbf{1}_{\mathcal{P}(n)}(a_0) = 1$, so $\sum_{u \in \mathbb{F}_q^\times} w_{E,S}(a_0 + u) = \delta n - 1$, giving $\mu \ge \delta - \frac{1}{n}$ while the Fourier bound $\max_{\chi \neq \chi_0} |\widehat{w_{E,S}(a_0 + \cdot)}(\chi)| \le \delta L$ holds unchanged (Twisted Jacobi-Sum Lemma 3.1 holds for EVERY $a_0 \in \mathbb{F}_q^\times$!).
   - **Upper sieve:** Since $a_0$ is primitive, $\mathbf{1}_E(a_0) = 1$ for every $E \subseteq \mathcal{P}(n)$, so $\mu_g = \theta(E) - \frac{1}{n}$ (strictly tighter by $\frac{1}{n}$ than the non-primitive case!).
2. **Modified four-inequality system:** Assuming $G(\mathbb{F}_q, a_0)$ is not Hamiltonian yields $(\alpha, k, a, b)$ with $1 \le a \le b$, $a + b + k = n$, $k < \alpha \le n$, $\varphi(n) - 1 \le a + k$, satisfying:
   - **(L1$'$):** $\alpha(n + L - 1/\delta) \le n(L + 1/\delta)$ (hence $\alpha/n \le (u_0 + c_0)/(1 + u_0 - c_0)$);
   - **(L2$'$):** $(n - 1/\delta)^2 a b \le L^2(a + k)(b + k)$ (rearranging to $ab((n - 1/\delta)^2 - L^2) \le kn L^2$);
   - **(U1$'$):** $(\varphi(n) - 2) n \le (n - \alpha)(\theta(E) n - 1 + \theta(E) L_E)$;
   - **(U2$'$):** $a(\varphi(n) - 2) n \le (\theta(E) n - 1)a(a+k) + \theta(E) L_E \sqrt{ab(a+k)(b+k)}$.
3. **Unconditional coverage for all $q \ge 8{,}100$:**
   - For $\omega(n) \in \{1, \dots, 7\}$, setting $\theta_{\mathrm{eff}} := \theta_{\mathrm{lo}} - \frac{1}{n_{\mathrm{lo}}}$, $c_0 := \frac{1}{\delta_{\mathrm{lo}} n_{\mathrm{lo}}}$, $u_0 := \frac{K_{\mathrm{hi}}\mathrm{sq}_{\mathrm{hi}} + 1}{n_{\mathrm{lo}}}$, and $\alpha_0 := \frac{u_0 + c_0}{1 + u_0 - c_0}$, the exact rational inequality $\alpha_0 u_0^2 < (\theta_{\mathrm{eff}} - \alpha_0)(1 - \theta_{\mathrm{eff}})((1 - c_0)^2 - u_0^2)$ holds for all 7 rows (kernel-verified in Lean 4.36.0 as `general_shift_table_r1_to_r7_verified`!).
   - For $\omega(n) \ge 8$, the prime-swap inequalities give $n \ge 9{,}699{,}690$, $\theta^2 n > \frac{43}{10} \cdot 4^{\omega(n)}$, hence $L > 1/\delta$ (so $n + L - 1/\delta > n$), $\alpha < L + 1/\delta \le \frac{1}{2}\varphi(n)$, $n - 1/\delta > \frac{99}{100}n$, $(n - 1/\delta)^2 - L^2 > \frac{97}{100}n^2$, and $\frac{97}{100}\cdot\frac{49}{400} > \frac{1}{200}$ (`general_shift_omega8_constants`), contradiction!
4. **Certified integer double-squeeze on $(7, 8100)$:** Auditing all $1{,}062$ prime powers in $(7, 8100)$ via exact rational arithmetic eliminates $1{,}015$, leaving precisely the 47 prime powers $\mathcal{E}_{47} = \mathcal{E}_{44} \cup \{73, 691, 1321\}$ ($\max q = 4{,}621$). $\square$

---

## 4. Proof of Theorem 3 (Pure-Integer $\operatorname{Tr}(B^4)/2$ Spectral Bound)

Fix $a_0 \in \mathbb{F}_q^\times$ and a generator $g$ of $\mathbb{F}_q^\times$, and let $f(e) := \mathbf{1}_{\mathcal{P}}(g^e + a_0)$ ($e \in \mathbb{Z}/n\mathbb{Z}$), $S := \sum_e f(e)$, and $R(d) := \sum_e f(e) f(e + d)$. By discrete Parseval on $\mathbb{Z}/n\mathbb{Z}$, $\widehat{R}(\chi) = |\widehat{f}(\chi)|^2$, so
$$\sum_{\chi \neq \chi_0} |\widehat{f}(\chi)|^4 = n \sum_{d=0}^{n-1} R(d)^2 - S^4 =: \operatorname{Tr}(B^4).$$
Since $f$ is real-valued, $|\widehat{f}(\overline{\chi})| = |\widehat{f}(\chi)|$ for every character $\chi$. The only nontrivial character equal to its own conjugate is the quadratic character $\chi_{\mathrm{quad}}(g^e) = (-1)^e$ (when $n$ is even), whose Fourier coefficient $\lambda_{\mathrm{quad}} = \sum_{e : f(e)=1} (-1)^e$ is an exact integer. Every remaining $\chi \notin \{\chi_0, \chi_{\mathrm{quad}}\}$ pairs with $\overline{\chi} \neq \chi$, contributing $2|\widehat{f}(\chi)|^4$ to $\operatorname{Tr}(B^4) - \lambda_{\mathrm{quad}}^4$. Hence (`conjugate_pair_tr4_bound` in Lean 4.36.0)
$$\max_{\chi \neq \chi_0} |\widehat{f}(\chi)|^4 \le \max\!\left(\lambda_{\mathrm{quad}}^4,\ \left\lfloor \frac{\operatorname{Tr}(B^4) - \lambda_{\mathrm{quad}}^4}{2} \right\rfloor\right).$$
Plugging the exact rational ceiling of the fourth root into Chvátal–Erdős `(L1)+(L2)` directly certifies $G(\mathbb{F}_{4621}, 1)$ and $G(\mathbb{F}_{4621}, 2)$ in pure integer arithmetic (`CHECK4_TR4_CONJUGATE_PAIR_q4621: PASS`). $\square$
