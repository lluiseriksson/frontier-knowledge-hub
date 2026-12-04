# Interlacing of Genus Polynomials for Iterated 3-Wheels and 3-Prisms (`arXiv:2612.06072`)

**Source:** Shi-Mei Ma, *Interlacing of genus polynomials for iterated 3-wheels and 3-prisms*, `arXiv:2612.06072` (`math.CO`).

## Summary of Zero-Float Exact Certification & Constructive Lean 4 Formalization

We independently certify the complete proof of **Theorem 1** (Gross–Mansour–Tucker–Wang Conjecture 1.1 for iterated 3-wheels $W_n$), **Theorem 2** (Stahl's Conjecture 6.9 / Liu–Wang Example 3.6(viii) for iterated 3-prisms $P_n$ and the strict interlacing chain $W_n \prec P_n \prec W_{n+1}$), and **Corollaries 1–3** using a pure-stdlib zero-float exact Python verifier ([verify_iterated_3wheel_3prism_genus.py](src/verify_iterated_3wheel_3prism_genus.py)) and a 20-theorem zero-dependency constructive Lean 4.36.0 formalization ([Iterated3Wheel3PrismGenus.lean](lean/Iterated3Wheel3PrismGenus.lean), `-DwarningAsError=true`, `0 sorry`, `0 Classical.choice`).

1. **Shared Characteristic Polynomial of Stahl's $M_8$ and Poshni–Khan–Gross's $M$ (`T1`–`T5`):**
   - Certifies identically over $\mathbb{Z}[x]$ that Stahl's prism transfer matrix $M_8$ and the Poshni–Khan–Gross wheel matrix $M$ share the **exact same characteristic polynomial**:
     $$\det(\lambda I - M_8) = \det(\lambda I - M) = \lambda^3 - (1+144x)\lambda^2 - 54x(2-29x+306x^2)\lambda + 5832x^3(1-11x),$$
     explaining via Cayley–Hamilton why $W_n$ and $P_n$ obey the identical third-order recurrence.
   - Certifies all Lemma 3.1 row-vector identities, `M_8^(n-1) v_8 = (54 P_{n-1}, (P_n - W_n)/(3x), W_n)^T` (`n = 1..15`), and all elimination identities (`eq:cross-elim`, `eq:staggered`, `eq:wheel-elim`, `11 H_n`).
2. **Constructive Sum-of-Squares Diagonal Dominance & All-$n$ Wheel Alternation (`T6`–`T10`, `T15`–`T19`):**
   - Certifies Lemma 2.2's strict diagonal dominance via the exact integer sum-of-squares identity $4 \cdot 972(17 q^2 + 51 pq + 972 p^2) = (1944p + 51q)^2 + 63495 q^2 > 0$ (`T6`) and contradiction core (`T7`).
   - Proves **by full induction for ALL $n \ge 1$** (`T10`) that $a_n = (-1)^{n-1} \cdot 27 \cdot 50^n W_n(-1/10)$ satisfies $a_n > 0$ and $a_{n+1} > 350 a_n$ (i.e., $-W_{n+1}(-1/10)/W_n(-1/10) > 7$, backed by exact margin $83/8750 > 0$).
   - Proves exact rational brackets $-11/100 < c < -105/1000 < d < -1/10$ separating the negative roots $c$ of $324x^2-3x-4$ and $d$ of $2028x^2-173x-40$ (`T12`), together with all-$n$ degree recurrences $\deg W_n = \lfloor 3n/2 \rfloor$, $\deg P_n = \lfloor (3n+1)/2 \rfloor$ (`T15`).
3. **Exact Zero-Float Sturm-Sequence Interlacing Certification ($n = 1 \dots 10$), Prism $n = 15$ Failure & Log-Concavity ($n = 1 \dots 25$):**
   - Pure rational Sturm chains + exact root-isolation bisection certify simple negative roots and ALL strict interlacing chains $W_n \prec P_n \prec W_{n+1}$, $(1+10x)W_n \prec W_{n+1}$, $54 P_{n-1} \prec H_n \prec W_n$, $W_n \prec f_n \prec P_n$, $g_n \prec f_n$, plus Corollary 1's zero-free gap (exactly $n - 1$ zeros of $W_n$ in $(-1/10, 0)$ and `0` in $[-104123/1000000, -1/10] \supset [d, -1/10]$) for $n = 1 \dots 10$.
   - Kernel-certifies the Prism `(-1/10)` Remark (`T11`): $t_n = 27 \cdot 50^n P_n(-1/10)$ alternates strictly for $n = 0 \dots 14$ and **first fails at $n = 15$** ($\lfloor P_{14}(-1/10)\rfloor = 1{,}408{,}265{,}642$, $\lfloor P_{15}(-1/10)\rfloor = 16{,}778{,}236{,}279$, ratio $\in (11, 12)$).
   - Verifies Poshni–Khan–Gross coefficientwise dominance $[x^g]W_n \le [x^g]P_n \le [x^g]W_{n+1}$ and Newton log-concavity $c_g^2 \ge c_{g-1} c_{g+1}$ across all $n = 1 \dots 25$ (degrees up to `38`).

## Artifacts

- Python verifier: `src/verify_iterated_3wheel_3prism_genus.py` (`python -W error`, `OVERALL: ALL PASS`, SHA-256 `a5837c82db3b949d5a00faa7e937ada4b5b77fc0fd3819e94c2106265e4128ee`)
- Deterministic certificate: `certificates/iterated_3wheel_3prism_genus_cert.json`
- Lean 4.36.0 proof: `lean/Iterated3Wheel3PrismGenus.lean` (`20/20` theorems, `0 sorry`, `0 warnings`, `0 Classical.choice`)
