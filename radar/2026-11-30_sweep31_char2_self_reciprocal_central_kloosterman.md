# Frontier Radar — Sweep #31 (2026-11-30)

- **Opportunity:** `OPP-2026-11-30-46` -> **Contribution #38** (`contributions/2026-11-30_char2-self-reciprocal-central-kloosterman/`)
- **Target Paper:** Hongfeng Wu & Li Zhu, *Central coefficients of self-reciprocal irreducible polynomials over finite fields of odd order*, `arXiv:2611.37758v1` (27 Nov 2026)
- **Status:** **PROVED, VERIFIED, FORMALIZED (Lean 4.36.0, 19/19 theorems, `0 Classical.choice`)**

## Frontier Delta
Wu & Zhu (`arXiv:2611.37758v1`) settled existence and equidistribution for central coefficients of self-reciprocal irreducible polynomials over finite fields of **odd** order $q$ (with exceptions up to $n = 4$ over $\mathbb{F}_3$, $O_q(q^{3n/4})$ error, and explicit bounds at $n \ge 16$), omitting characteristic $2$ ($q = 2^e$).

We completely resolve the **characteristic-$2$ counterpart** for all $q = 2^e \ge 2$, $n \ge 1$, $a \in \mathbb{F}_q$ in closed form:
1. **Theorem 1 (Exact Bijection & Linear $L$-Function Hyper-Kloosterman Identity):** $N_q(n, 0) = 0$; for $a \in \mathbb{F}_q^\times$, $N_q(n, a)$ counts monic irreducibles $H \in \mathcal{M}_n(\mathbb{F}_q)$ with $H(0) = a^{-1}$ and $\operatorname{Tr}(\operatorname{tr}(H)) = 1$. Every $L(u, \chi, \psi_1)$ collapses to the linear polynomial $1 + G(\chi, \psi_1) u$, yielding the exact identity $W_q(n, a) = \frac{q^n - 1}{2(q-1)} + \frac{(-1)^n}{2}\mathrm{Kl}_n(\mathbb{F}_q; a^{-1})$ (plus exact quartic $N_q(2,a) = \frac{q+1+\mathrm{Kl}_2(a^{-1})}{4}$ and sextic formulas).
2. **Theorem 2 (Complete Classification — Zero Exceptions for All $n \ge 2, a \neq 0$):** Elementary $|G(\chi, \psi_1)| = \sqrt{q}$ alone (ZERO Weil bounds, ZERO finite-field case tables!) proves $N_q(n, a) \ge 1$ unconditionally for every $q = 2^e \ge 2, n \ge 2, a \in \mathbb{F}_q^\times$ (and exact sharp $N_4(3, a) \ge 2$).
3. **Theorem 3 (Square-Root Equidistribution & Explicit $D_q^{(2)}(n) < 1/2$ for All $n \ge 3$):** Error $O_q(q^{n/2}/n)$ around $\frac{q^n}{2n(q-1)}$ ($q^{n/4}$ sharper than odd-$q$ $O_q(q^{3n/4})$), with explicit $D_q^{(2)}(n) < 1/2$ and $N_q(n, a) > \frac{q^n}{4n(q-1)}$ unconditionally for ALL $q = 2^e \ge 2, n \ge 3$ (vs. $n \ge 16$ for odd $q$).
4. **Theorem 4 (Exact Hyper-Kloosterman Congruences):** Proves $\mathrm{Kl}_{2^k}(\mathbb{F}_{2^e}; c) \equiv -\frac{q^{2^k}-1}{q-1} \pmod{2^{k+1}}$ (and $\equiv -1 \pmod{2^{k+1}}$ for $e \ge k+1$, generalizing Carlitz 1969 to all $k \ge 1$) and $\mathrm{Kl}_p(\mathbb{F}_{2^e}; c) \equiv \frac{q^p-1}{q-1} - 2\sum_{b^p=c^{-1}}\mathbf{1}_{\operatorname{Tr}(b^{-1})=1} \pmod{2p}$ for all odd primes $p$.

## Artifacts & Checks
- Note: [`contributions/2026-11-30_char2-self-reciprocal-central-kloosterman/NOTE.md`](../contributions/2026-11-30_char2-self-reciprocal-central-kloosterman/NOTE.md)
- Python verifier (`SHA256-16: 4fa1703c94288828`, `OVERALL: ALL PASS`, zero floats): [`src/verify_char2_self_reciprocal.py`](../contributions/2026-11-30_char2-self-reciprocal-central-kloosterman/src/verify_char2_self_reciprocal.py)
- Lean 4.36.0 kernel (`-DwarningAsError=true`, 19/19 theorems, `0 sorry`, `0 Classical.choice`): [`lean/Char2SelfReciprocalKloosterman.lean`](../contributions/2026-11-30_char2-self-reciprocal-central-kloosterman/lean/Char2SelfReciprocalKloosterman.lean)
