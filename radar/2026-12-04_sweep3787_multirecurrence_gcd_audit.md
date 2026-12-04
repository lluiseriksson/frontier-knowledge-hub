# Sweep #3787 — Five Critical Counterexamples, Proof Audits & Constructive Lean 4 Formalization of Nair–Rout's *GCDs for Multi-Recurrence Sequences* (`arXiv:2612.05959`)

- **Date:** 2026-12-04
- **Paper:** Parvathi S Nair & S. S. Rout, *Greatest common divisors for multi-recurrence sequences*, `arXiv:2612.05959` (`math.NT`)
- **Contribution:** [#3686 — `contributions/2026-12-04_multirecurrence_gcd_audit/NOTE.md`](../contributions/2026-12-04_multirecurrence_gcd_audit/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-04-3810` | **Lemma ID:** `LEM-2026-12-04-333315653`
- **Verification:** Pure-stdlib zero-float exact verifier `OVERALL: ALL PASS` (`4 ms`, SHA-256 `e3d67135d5d493cd7917c995ebb190e154a06f4b54fcbefb40cfc3fd58cb1e33`) + 20-theorem universal zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Five Critical Findings & Sound Core
1. **F1 — False Main Theorem (`Theorem 1.4(ii)`, line 164):** Inverts hypothesis (`"not separated"` instead of `"separated"`) AND commits a quantifier fallacy (`T4`). Universally refuted by $U(m_1,m_2)=2^{m_1}3^{m_2}-1, V(n_1,n_2)=2^{n_1}3^{n_2}-1$ on $\mathbf{m}=(k,k), \mathbf{n}=(2k,2k)$: $6^k-1 \mid 6^{2k}-1$ and $\gcd = 6^k-1 > 4^k = 2^{2k}$ for ALL $k \ge 1$ (`T1`–`T3`).
2. **F2 — Triple Refutation of `Example 1.3` (lines 127–147):** $2^{m_1}3^{m_2}+1$ is always odd, so $2 \mid U(m_1,m_2) \iff 2 \mid m_1$ (`T5`–`T6`; $U(1,1)=7, V(3,1)=225, \gcd=1$); exact Bézout identity $2(2\cdot 3^{2k}+1)-(2\cdot 3^k-1)(2\cdot 3^k+1)=3$ proves $\gcd(U(1,k), V(1,2k)) = 1$ ($\log\gcd = 0$!) for ALL $k \ge 1$ (`T7`–`T8`); plus infinitely many zeros $U(0, m_2)=0$ on $\mathbb{N}_0^2$ (`T9`).
3. **F3 — False Claims in `Lemma 3.1` Proof (lines 342, 350, 358):** $r=1$ claims $-\log^-|U|_v = 0 < -\log^-|u_1|_v$ fail when $|\alpha_{1j}|_v=1$ (`U=1/2` at $v=\infty$ or `U=2` at $v=2$, `T10`); line 358 claims projective height $h(\alpha(\mathbf{n}))=n_1 c_1 + \dots + n_t c_t$ is linear, refuted by non-degenerate $[2^{n_1}:3^{n_2}]$ where $H(1,0)=2, H(0,1)=3, H(1,1)=3 \ne 6$ (`T11`–`T13`).
4. **F4–F5 — Structural & Copy-Paste Defects (`T14`–`T16`):** Line 90 `"for every 1<=i<j<=r"` allows degenerate $r=3$ pairs; Theorem 3.2 has index typo $|n_i|h(\gamma_i)$, unproved dismissal of Thm 2.3(ii) (fails on $\Lambda=\{(n,n)\}$), and invalid single-$\gamma_i$ subgroup restriction (lines 516–520); Proof of Thm 1.4(i) (lines 584–593) contains a garbled $t=1$ copy-paste.
5. **Positive Sound Core (`T17`–`T20`):** Formally certifies Lemma 2.5's shift-operator factorization, degree drop/preservation & $\Delta^3$ annihilation, and Lemma 2.6's worked example $(m_1+2m_2+1)6^{m_1}2^{m_2}$.
