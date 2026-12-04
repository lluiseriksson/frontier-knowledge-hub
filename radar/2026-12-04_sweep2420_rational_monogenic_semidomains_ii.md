# Sweep #2420 — Rational Monogenic Semidomains II & Prime-Numerator Strong Atoms (Open Problem 5.15) (`arXiv:2611.38423`)

- **Source:** Felix Gotti, Keshav Karumbu, Hyun-Jin Kim, Vincent Wang, *Factorization in rational monogenic semidomains II*, `arXiv:2611.38423` (`math.AC`).
- **Contribution:** [`contributions/2026-12-04_rational_monogenic_semidomains_ii/NOTE.md`](../contributions/2026-12-04_rational_monogenic_semidomains_ii/NOTE.md) (Contrib #2351, `OPP-2026-12-04-2443`, `LEM-2026-12-04-333315616`).
- **Key New Result (Partial Resolution of Open Problem 5.15):**
  - Contrasting Theorem 5.14(2) (where atomicity forced $\mathcal{A}_{\mathrm{str}}(S_q^*) = \{q\}$ for non-prime-power $\den(q)$), we prove that whenever $q = a/b \in (0,1)$ has $a \ge 2$, $b$ non-prime-power, and all primes $p \mid b$ exceeding $a$ (Theorem 5.9 antimatter regime), **every** prime-numerator element $u = P/b^k$ ($P = \sum_{j=0}^k c_j a^j b^{k-j} \in \mathbb{P}$, $1 \le c_0, c_k < a$, $0 \le c_j < a$) AND **every** ordinary prime $p < a$ ($k=0$) is a **strong atom** of $S_q^*$ distinct from $q$.
  - Certified explicit witnesses ($k \le 3$): $q=2/15$ (`17/15, 229/225, 3833/3375`), $q=2/35$ (`37/35, 1229/1225`), $q=3/35$ (`2` + 9 more), $q=3/55$ (`2` + 11 more); hence $|\mathcal{A}_{\mathrm{str}}(S_q^*)| \ge 2$ unconditionally for every $a \ge 3$ in this regime.
  - Full exact verification of Thm 4.2, Ex 5.6 ($n=3..12$), Table 1 (`Ex 5.12`), Ex 6.2, Ex 6.6, Prop 6.12 ($L=330$), Ong-Ponomarenko Frobenius (12 cases), and Thm 7.10 / Ex 7.2-7.12.
- **Verification:** Python `-W error` `ALL PASS` (`7 ms`, SHA-256 `21ddaadc49f57a4c6880cc1952c9fb6d6b5c7f22e32540c6a8ddd73ad6f55e87`), Lean 4.36.0 `20/20` constructive (`0 sorry`, `0 warnings`, `0 Classical.choice`).
