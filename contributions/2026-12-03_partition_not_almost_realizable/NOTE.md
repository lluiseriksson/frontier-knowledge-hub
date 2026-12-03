# The Partition Sequence Is Not Almost Realizable (`arXiv:2611.40190`)

- **Paper:** Elias Badalov, *The partition sequence is not almost realizable* (`arXiv:2611.40190`, `math.CO` / `math.NT`, Nov 29 2026) — resolves Geng-Rui Zhang's Conjecture 23.
- **Verification Status:** **ALL PASS** — Pure-stdlib zero-float exact verifier (`240 ms`, SHA-256 `95399c16d395536b865bdce452bba4e232b30cad43d338a951c3297a82490dd1`) + **20 / 20** zero-dependency constructive Lean 4.36.0 theorems (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, **`0 Classical.choice`**).

---

## Key Results, Minimal Witness Census, and Sharpening of Proposition 8

### 1. Strict Sharpening of `Proposition 8` (Effective Sturm–Hecke Witness Bound, `T10`–`T11`)
In `Section 4` (`Proposition 8`, `lines 156–168`), Badalov proves that for any prime $r > B + b$ with $r \equiv 1 \pmod{L \ell}$, a witness to $a(Mn) \not\equiv a(n) \pmod{\ell}$ occurs with $n \le \lfloor (r^2 - 1)b / D \rfloor$.
- We formally prove the exact exponent-coverage inequality $b + D(J + 1) > r^2 b$ (`T10`) AND show (`T11`) that the prime threshold **`r > B + b` strictly relaxes to `r > max(B, b)`**:
  - For every $1 \le m \le B$, $r > B \implies m < r$ (so $m/r \notin \mathbb{Z}_{>0}$) and $r m \le r^2 \le r^2 b$ (since $b \ge 1$);
  - $r > b \implies r m > b$ for all $m \ge 1$, and at $m = r b$ we have $r^2 b > b$.
  Verified across `240` parameter combinations in Python and proved universally over $\mathbb{N}$ in Lean (`T11`).

### 2. Exact Minimal Witness Census $n_{\min}(\ell, j)$ for All 62 Primes $\ell < 300$, Higher Powers, & Euler Products (`T12`–`T20`)
Computing exact $p(0..3000)$ via Euler's pentagonal recurrence (zero floats) and constructing a pure structural partition DP inside Lean 4.36.0 (`partTable`, `0` axioms!):
- **All 62 primes $\ell < 300$:** 58 of 62 already fail at $n_{\min}(\ell, 1) = 1$; **only 4 primes** $< 300$ satisfy $p(\ell) \equiv 1 \pmod{\ell}$ and require $n_{\min} > 1$:
  - $\ell = 7$: $n_{\min} = 3$ ($p(7) = 15 \equiv 1$, $p(14) = 135 \equiv 2$, $p(21) = 792 \equiv 1 \not\equiv 3 \pmod 7$, proved axiom-free in `T16`),
  - $\ell = 11$: $n_{\min} = 2$ ($p(11) = 56 \equiv 1$, $p(22) = 1002 \equiv 1 \not\equiv 2 \pmod{11}$, proved axiom-free in `T17`),
  - $\ell = 157$: $n_{\min} = 2$ ($p(314) \equiv 3 \not\equiv 2 \pmod{157}$),
  - $\ell = 239$: $n_{\min} = 2$ ($p(478) \equiv 27 \not\equiv 2 \pmod{239}$).
- **Higher Prime Powers $\ell^j$ (`17` powers):** Notably $n_{\min}(2, 2) = 7$ — $p(4n) \equiv p(n) \pmod 2$ holds for all $n = 1..6$ and first fails at $p(28) = 3718 \equiv 0 \not\equiv 1 \equiv 15 = p(7) \pmod 2$ (proved axiom-free in `T13`!).
- **Eq. (1) Frobenius $U_M$-Extraction (`T20`):** Verified $U_M(E^{M-1}) - 1 \equiv (U_M A - A) E \pmod{\ell}$ and exact agreement of first nonzero index across $M \in \{2, 4, 8, 3, 9, 5, 7, 11\}$.
- **`Theorem 7` Finite Euler Products:** Verified Newman–Gordon–Hughes weight integrality (`T8`), mod-24 divisibility (`T9`), Ligozat positivity, and explicit minimal witnesses for $c_1 = 2$, $c_1 = 3$, $(c_1, c_2) = (1, 1)$, and $(c_1, c_3) = (1, 1)$.

### 3. Complete Algebraic Verification of `Lemma 2`, `Lemma 4`, & `Theorem 6` (`T1`–`T7`)
- `Lemma 2` (Dold congruences & scaling obstruction `T1`–`T3`, `504` dynamical checks).
- `Lemma 4` (Sieve conjugation $R_{t/D} \gamma R_{-t/D} \in \Gamma_1(K)$ for $\gamma \in \Gamma_1(KD^2)$, `T4`–`T6`, `540` exact matrix checks) and `Theorem 6` (dilation conjugation $\Gamma_1(N^2) \to \Gamma(N)$, `T7`, `20` checks).

---

## Artifacts
- Verifier: [`src/verify_partition_not_almost_realizable.py`](src/verify_partition_not_almost_realizable.py)
- Certificate: [`certificates/partition_not_almost_realizable_cert.json`](certificates/partition_not_almost_realizable_cert.json)
- Lean 4.36.0 proof: [`lean/PartitionNotAlmostRealizable.lean`](lean/PartitionNotAlmostRealizable.lean)
