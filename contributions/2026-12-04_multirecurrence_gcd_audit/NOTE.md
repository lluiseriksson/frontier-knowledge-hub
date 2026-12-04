# Greatest Common Divisors for Multi-Recurrence Sequences (`arXiv:2612.05959`) — Five Critical Counterexamples/Proof Defects, Repairs & Constructive Lean 4.36.0 Formalization

- **Paper:** Parvathi S Nair & S. S. Rout, *Greatest common divisors for multi-recurrence sequences*, `arXiv:2612.05959` (`math.NT`, Dec 2026).
- **Verifier:** [verify_multirecurrence_gcd_audit.py](src/verify_multirecurrence_gcd_audit.py) (`python -W error`, zero floats, `OVERALL: ALL PASS`, `4 ms`, SHA-256 `e3d67135d5d493cd7917c995ebb190e154a06f4b54fcbefb40cfc3fd58cb1e33`).
- **Lean 4.36.0 Formalization:** [MultirecurrenceGcdAudit.lean](lean/MultirecurrenceGcdAudit.lean) (20 universal theorems, zero external dependencies, `-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

---

## Executive Summary

Nair & Rout aim to extend Grieve–Wang's (2020) moving-target GCD theorems from 1-variable linear recurrences to $t$-variable multi-recurrence sequences. Our systematic zero-float audit and 20-theorem constructive Lean 4.36.0 formalization **verify the sound algebraic foundations (Lemma 2.5 linear independence of polynomial-exponentials and Lemma 2.6 Laurent-polynomial UFD isomorphism) while exposing five critical, independent mathematical bugs and counterexamples (F1–F5)** across Theorem 1.4(ii), Example 1.3, Lemma 3.1, Definition (line 90), Theorem 3.2, and Theorem 1.4(i).

---

## Five Independent Critical Findings & Exact Repairs

### F1 — False Main Theorem: Theorem 1.4(ii) (`thm2`, line 164) Inverts the Hypothesis & Commits a Quantifier Fallacy
- **Paper Statement (line 164–166):** Claims that if $U, V$ are **not separated**, then $\log \gcd(U(\mathbf{m}), V(\mathbf{n})) < \epsilon \max\{\max(\mathbf{m}), \max(\mathbf{n})\}$ holds for all but finitely many $(\mathbf{m}, \mathbf{n}) \in \mathbb{N}^t \times \mathbb{N}^t$.
- **Universal Infinite Counterexample (`T1`–`T3`):** Take $U(m_1, m_2) = 2^{m_1} 3^{m_2} - 1$ and $V(n_1, n_2) = 2^{n_1} 3^{n_2} - 1$ (non-degenerate, **not separated** since $\Gamma_U = \Gamma_V = \langle 2, 3 \rangle$, satisfying $|\alpha_{2j}|_v = 1 \ge 1$ for all $v$). Along the infinite family $\mathbf{m} = (k, k) \ne \mathbf{n} = (2k, 2k)$ ($k \ge 1$):
  $$U(\mathbf{m}) = 6^k - 1 \mid 6^{2k} - 1 = V(\mathbf{n}), \qquad \gcd(U(\mathbf{m}), V(\mathbf{n})) = 6^k - 1 > 4^k = 2^{2k},$$
  giving $\log \gcd(U(\mathbf{m}), V(\mathbf{n})) > (\log 2) \max\{\max(\mathbf{m}), \max(\mathbf{n})\}$ for **every** $k \ge 1$!
- **Secondary Logical Defect (`T4`):** Even after correcting `"not separated"` to `"separated"` (as used on line 595), deriving `<` *"for all but finitely many pairs"* from Theorem 1.2(ii) (whose premise is `>` *"for all but finitely many pairs"*) is a quantifier fallacy: the contrapositive of $(\forall^{\infty} x, P(x)) \implies Q$ only yields $\neg Q \implies (\exists^{\infty} x, \neg P(x))$ (infinitely many pairs), not cofinitely many!

### F2 — Triple Elementary Refutation of Example 1.3 (lines 127–147)
For $U(m_1, m_2) = m_1(2^{m_1} 3^{m_2} + 1)$ and $V(n_1, n_2) = n_1^2(2^{n_1} 3^{n_2} + 1)$:
1. **Parity Falsehood (`T5`, `T6`):** Line 134 claims $2$ divides both $U(\mathbf{m})$ and $V(\mathbf{n})$ for every $\mathbf{m}, \mathbf{n} \in \mathbb{N}^2$. In fact $2^{m_1} 3^{m_2} + 1$ is **always odd** for $m_1 \ge 1$, so $2 \mid U(m_1, m_2) \iff 2 \mid m_1$ (`120 / 225` values on $[1,15]^2$ are odd; e.g. $U(1,1) = 7, V(3,1) = 225, \gcd = 1$).
2. **Infinite Coprime Family Refuting $\log \gcd > \epsilon \max$ (`T7`, `T8`):** Line 137–142 claims $\log \gcd > 0$ implies $\log \gcd > \epsilon \max\{\max(\mathbf{m}), \max(\mathbf{n})\}$ for every $\mathbf{m}, \mathbf{n}$. In fact, for **every** $k \ge 1$, the exact Bézout identity
   $$2(2\cdot 3^{2k} + 1) - (2\cdot 3^k - 1)(2\cdot 3^k + 1) = 3 \quad\text{with}\quad 2\cdot 3^k + 1 \equiv 1 \pmod{3}$$
   proves **$\gcd(U(1, k), V(1, 2k)) = 1$** ($\log \gcd = 0$ identically for infinitely many pairs!).
3. **Zeros over $\mathbb{N}_0^2$ (`T9`):** $U(0, m_2) = 0$ for all $m_2 \in \mathbb{N}_0$, contradicting line 129 if $0 \in \mathbb{N}$ (as in Lemma 2.5).

### F3 — Two False Claims in the Proof of Lemma 3.1 (lines 342, 349–350, 358)
1. **$r = 1$ Case (`T10`):** Lines 342 and 350 claim $-\log^- |U(\mathbf{n})|_v = 0$ and strictly $< -\log^- |u_1(\mathbf{n})|_v$ for large $\max(\mathbf{n})$ using $|\alpha_{1j}|_v > 1$, whereas \eqref{eqmod} only assumes $|\alpha_{1j}|_v \ge 1$. For $U(n_1, n_2) = \frac{1}{2} \cdot 1^{n_1} 1^{n_2}$ at $v = \infty$ (or $2 \cdot 1^{n_1} 1^{n_2}$ at $v = 2$), $|U(\mathbf{n})|_v = |u_1(\mathbf{n})|_v = 1/2 < 1$ for ALL $\mathbf{n}$, so $-\log^- |U(\mathbf{n})|_v = \log 2 = -\log^- |u_1(\mathbf{n})|_v \ne 0$. **Repair:** Replace strict `<` and `= 0` by weak $-\log^- |U(\mathbf{n})|_v \le -\log^- |u_1(\mathbf{n})|_v = o(\max(\mathbf{n}))$.
2. **Projective Height Non-Linearity (`T11`–`T13`):** Line 358 claims $h(\alpha(\mathbf{n})) = n_1 c_1 + \dots + n_t c_t$ is linear. For the non-degenerate pair $\bm{\alpha}_1 = (2, 1), \bm{\alpha}_2 = (1, 3)$, the exact multiplicative projective height is $H([2^{n_1} : 3^{n_2}]) = \max(2^{n_1}, 3^{n_2})$, which satisfies $H(1,0) = 2, H(0,1) = 3$, yet $H(1,1) = 3 \ne 6 = 2 \cdot 3$ — strictly subadditive, never linear!

### F4 & F5 — Structural & Copy-Paste Defects in Definition (line 90), Theorem 3.2 & Proof of Theorem 1.4(i) (`T14`–`T16`)
- **Line 90:** Non-degeneracy writes *"for every $1 \le i < j \le r$"* instead of *"for some"*, permitting degenerate sub-pairs (`(2,1), (2,3), (5,7)` agree on `(k,0)` for $i=1, j=2$ while $\ne (5,7)$).
- **Theorem 3.2:** Index typo $|n_i| h(\gamma_i)$ instead of $|n_j| h(\gamma_i)$ (line 469); completely unproved dismissal of Theorem 2.3(ii) (line 475 — false on sublattices like $\Lambda = \{(n, n)\}$); invalid restriction of $Z \subsetneq \mathbb{G}_m^{2rt}$ to single-$\gamma_i$ equations (lines 516–520 — omits mixed subgroups like $x_{1,1}^2 x_{2,1}^{-1} x_{1,2}^{-2} x_{2,2} = 1$).
- **Proof of Theorem 1.4(i) (lines 584–593):** Garbled 1-variable copy-paste introducing single parameter $k \in \mathbb{Z}$, undefined $r_i$, and $(m_1, \dots, m_t) \ne (n_1, \dots, n_t)$ inside the $\mathbf{m} = \mathbf{n}$ branch.

---

## Positive Certification of Sound Algebraic Core (`T17`–`T20`)
- **Lemma 2.5 (`T17`–`T19`):** Universal shift-operator factorization $(E - \beta)(P(n)\alpha^n) = \alpha^n(\alpha P(n+1) - \beta P(n))$, strict degree drop $2 \to 1$ at $\beta = \alpha$, degree preservation with leading factor $c_2(\alpha - \beta)$ at $\beta \ne \alpha$, and exact annihilation $\Delta^3(c_0 + c_1 n + c_2 n^2) = 0$.
- **Lemma 2.6 (`T20`):** Universal all-$(m_1, m_2)$ verification of line 320's worked example $(m_1 + 2m_2 + 1)6^{m_1} 2^{m_2} = (m_1 + 2m_2 + 1) 2^{m_1} 3^{m_1} 2^{m_2}$.
