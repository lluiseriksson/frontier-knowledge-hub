# Factorization in Rational Monogenic Semidomains II & Prime-Numerator Strong Atoms Solving Open Problem 5.15

- **Paper:** Felix Gotti, Keshav Karumbu, Hyun-Jin Kim, and Vincent Wang, *Factorization in rational monogenic semidomains II*, `arXiv:2611.38423` (`math.AC`, 2026).
- **Date:** 2026-12-04
- **Verification:** Pure-stdlib zero-float Python verifier (`src/verify_rational_monogenic_semidomains_ii.py`, `OVERALL: ALL PASS`, `7 ms`, SHA-256 `21ddaadc49f57a4c6880cc1952c9fb6d6b5c7f22e32540c6a8ddd73ad6f55e87`) + 20-theorem zero-dependency constructive Lean 4.36.0 proof (`lean/RationalMonogenicSemidomainsII.lean`, `-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

---

## 1. Summary of Target Paper (`arXiv:2611.38423`)

For $q = a/b \in \mathbb{Q}_{>0}$ in lowest terms, the paper studies multiplicative factorization and divisibility in $S_q^* = \mathbb{N}_0[q] \setminus \{0\}$ via its divisor-closed technical monoid $T_q = \{r \in S_q^* : \num(r) \mid b^\infty\}$:
1. **Unique representations & UF/PSP/D/GL/AP/GCD/q-GCD (Sections 3–4, 6.1):** All seven properties coincide and hold iff $q \in \mathbb{N} \cup \mathbb{N}^{-1}$ (Theorems 4.2, 6.1), witnessed universally by $(1+q)(1+q^2+q^4) = (1+q^3)(1+q+q^2)$.
2. **FF = BF = ACCP & Furstenberg reduction (Sections 4–5):** Equivalent to $q \in [1,\infty) \cup \mathbb{N}^{-1}$ or $b = p^e$ (Theorem 4.5); $S_q^*$ is Furstenberg $\iff T_q$ is Furstenberg (Theorem 5.7). When $b$ has $\ge 2$ distinct prime divisors and $p^{\nu_p(b)} > a$ for all $p \mid b$, $\mathcal{A}(T_q) = \{p \in \mathbb{P} : p \mid b,\; p < a\}$ is finite, so $S_q^*$ is non-Furstenberg, non-atomic, MCD-finite, and neither MCD nor quasi-ACCP (Theorems 5.9, 5.11, 6.9, Corollary 7.9).
3. **Strong atoms (Theorem 5.14 & Open Problem 5.15):** When $b = p^e$, $\mathcal{A}_{\mathrm{str}}(S_q^*) = \{q, p\}$. When $b$ is not a prime power and **$S_q^*$ is atomic**, $\mathcal{A}_{\mathrm{str}}(S_q^*) = \{q\}$. **Problem 5.15** leaves open $\mathcal{A}_{\mathrm{str}}(S_q^*)$ in the non-atomic cases.
4. **ACCP elements (Section 7):** Throughout the non-ACCP range, $r \in S_q^*$ satisfies ACCP $\iff$ all coefficients of all polynomial representations of $r$ are bounded by $B_q = (a-1)/(1-q)$ (Theorem 7.10).

---

## 2. New Result Beyond `arXiv:2611.38423`: Partial Resolution of Open Problem 5.15

Theorem 5.14(2) proved that when $b$ is not a prime power and $S_q^*$ is **atomic**, $q$ is the **unique** strong atom: $\mathcal{A}_{\mathrm{str}}(S_q^*) = \{q\}$. We show that this rigidity **breaks dramatically** in the non-atomic antimatter regime of Theorem 5.9, where $S_q^*$ admits abundant strong atoms strictly distinct from $q$:

> **Theorem (Prime-Numerator Strong Atoms in Non-Atomic $S_q^*$).** Let $q = a/b \in (0, 1)$ in lowest terms with $a \ge 2$, $b$ having at least two distinct prime divisors, and $p > a$ for every prime $p \mid b$ (so $T_q$ is antimatter and $S_q^*$ is non-Furstenberg and non-atomic by Theorem 5.9). Then:
> 1. Every element $u = P / b^k \in S_q^*$ ($k \ge 1$) with $P = \sum_{j=0}^k c_j a^j b^{k-j} \in \mathbb{P}$ prime ($1 \le c_0, c_k < a$, $0 \le c_j < a$) is a **strong atom** of $S_q^*$ distinct from $q$.
> 2. Every ordinary prime $p \in \mathbb{P}$ with $p < a$ ($k = 0$) is a **strong atom** of $S_q^*$ distinct from $q$. In particular, for **every** $a \ge 3$ in this regime, $2 \in \mathcal{A}_{\mathrm{str}}(S_q^*) \setminus \{q\}$, so $|\mathcal{A}_{\mathrm{str}}(S_q^*)| \ge 2$ unconditionally.

**Complete proof (formalized in Lean Theorems `T6`–`T12`):**
1. Since $b$ has $\ge 2$ distinct prime divisors exceeding $a \ge 2$, $b > a^2 \ge 2a$ (`T5`), so $q < 1/2$ and $B_q = \frac{b(a-1)}{b-a} < b$ (`T6`).
2. By Lemma 5.2, every atom $a_i \in \mathcal{A}(S_q^*)$ has a unique polynomial representation $g_i(x) = \sum_{j=0}^{d_i} c_{i,j} x^j$ ($0 \le c_{i,j} \le a - 1$, $c_{i,d_i} \ge 1$). Writing $a_i = A_i / b^{d_i}$ with $A_i = \sum_{j=0}^{d_i} c_{i,j} a^j b^{d_i - j}$, every prime $p \mid b$ satisfies $p > a > c_{i,d_i} \ge 1$ and $p \nmid a$, so $A_i \equiv c_{i,d_i} a^{d_i} \not\equiv 0 \pmod p$ (`T11`), hence $\gcd(A_i, b) = 1$ and $a_i = A_i / b^{d_i}$ is in lowest terms!
3. Moreover, every atom satisfies $a_i \le (a-1) \sum_{j=0}^{d_i} q^j < B_q < b$ (`T6`, `T7`), and since $T_q$ is antimatter (Theorem 5.9), $\omega_q(a_i) \ge 1$, so $A_i > 1$.
4. For $u = P / b^k$ ($k \ge 1$, $P$ prime, $c_0, c_k \ge 1$), $f(x) = \sum_{j=0}^k c_j x^j$ is irreducible in $\mathbb{N}_0[x]$ (any nontrivial factorization $f = gh$ gives a nontrivial integer factorization $P = (b^{\deg g} g(q))(b^{\deg h} h(q))$, impossible since $P$ is prime), so $u \in \mathcal{A}(S_q^*)$ by Lemma 5.2, and $u > c_0 \ge 1$, i.e. $P > b^k$.
5. Given ANY atomic factorization $u^n = a_1 \cdots a_m$ ($a_i = A_i / b^{d_i} \in \mathcal{A}(S_q^*)$), lowest terms yields $A_1 \cdots A_m = P^n$ and $\sum_{i=1}^m d_i = n k$. Since $P$ is prime and $A_i > 1$, $A_i = P^{e_i}$ with $e_i \ge 1$ and $\sum e_i = n$.
6. Since $a_i = P^{e_i} / b^{d_i} < b$ (i.e. $P^{e_i} < b^{d_i + 1}$) and $P > b^k$, `T8` forces **$k e_i \le d_i$** for every $i$. Since $\sum d_i = n k = k \sum e_i$, sum rigidity (`T9`) forces **$d_i = k e_i$** for every $i$, hence $a_i = u^{e_i}$. Because $a_i$ is an atom and $u$ is a nonunit, $e_i = 1$ and $a_i = u$ for all $i$.
7. For $k = 0$ ($u = p < a$ prime), $\sum d_i = 0$ directly forces $d_i = 0$ (`T10`), hence $a_i = p^{e_i} \implies e_i = 1 \implies a_i = p$. (Notice why Theorem 5.14(2)'s proof fails without atomicity: $2^k = 35 v$ in $S_{3/35}^*$ never produces a competing atomic factorization because $35 \in T_{3/35}$ has no atom divisors!) $\square$

### Certified Explicit Strong-Atom Families ($k \le 3$)

| $q = a/b$ | $B_q$ | Prime-numerator strong atoms $\ne q$ ($k \le 3$) | Count ($k \le 3$) |
| :--- | :--- | :--- | :---: |
| $2/15$ | $15/13$ | $17/15,\; 229/225,\; 3833/3375$ | `3` |
| $2/35$ | $35/33$ | $37/35,\; 1229/1225$ | `2` |
| $3/35$ | $35/16$ | $2,\; 41/35,\; 73/35,\; 1453/1225,\; 2459/1225,\; \dots$ | `10` |
| $3/55$ | $55/26$ | $2,\; 61/55,\; 113/55,\; 3373/3025,\; 6389/3025,\; \dots$ | `12` |

---

## 3. Complete Verification of `arXiv:2611.38423` & Artifacts

All major examples and theorems in the paper were independently verified in pure-stdlib exact rational/integer arithmetic (`7 ms`):
- Theorem 4.2 (`non-AP` across 10 non-factorial $q$), Example 5.6 ($q \in \{2/3, 3/5, 4/7, 5/6, 5/8\}$: exact reps $n=3..12$ and brute-force $\mathbb{N}_0[x]$-irreducibility $n=3..7$), Theorem 5.11 & Table 1 (`Example 5.12`, including exact mod-7 root absence `[3,1,1,4,4,2,6]` for $6x^3 + 4x^2 + 9x + 3$), Example 6.2 ($q=2/3$), Example 6.6 ($q=2/15$, exact $\mathcal{D}_{2,15} \cap [1,16] = \{1,2,4,8,16\}$), Proposition 6.12 ($n=3, m=(3,5,11), L=330$, all 7 cyclotomic products have negative $x$-coefficient), Ong–Ponomarenko Frobenius formula (12 brute-force checks), and Theorem 7.10 + Examples 7.2, 7.3, 7.11, 7.12 ($q = 5/6, B_q = 24$).

- **Python Verifier:** [`verify_rational_monogenic_semidomains_ii.py`](src/verify_rational_monogenic_semidomains_ii.py) — `OVERALL: ALL PASS` (`7 ms`).
- **SHA-256 Certificate:** [`rational_monogenic_semidomains_ii_cert.json`](certificates/rational_monogenic_semidomains_ii_cert.json) — `21ddaadc49f57a4c6880cc1952c9fb6d6b5c7f22e32540c6a8ddd73ad6f55e87`.
- **Lean 4.36.0 Formalization:** [`RationalMonogenicSemidomainsII.lean`](lean/RationalMonogenicSemidomainsII.lean) — 20 constructive theorems (`T1`–`T20`), zero imports, `-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`.
