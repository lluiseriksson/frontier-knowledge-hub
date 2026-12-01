# Radar Sweep — Durfee Cubes and Higher-Order $q$-Identities (`arXiv:2611.41587v1`)

- **Date:** 2026-12-01
- **Target:** M. M. Dreeckmeier & D. Nyirenda, *Durfee Cubes and Higher-Order $q$-Identities for Partitions*, [`arXiv:2611.41587v1`](https://arxiv.org/abs/2611.41587) (`math.CO`).
- **Action:** Full forensic $\mathbb{Z}[[q,z]]$ audit + structural unification via four zero-curl discrete 1-forms on $\mathbb{Z}^2$ + Lean 4.36.0 (`0 Classical.choice`) formalization.
- **Contribution:** `contributions/2026-12-01_durfee-cubes-discrete-stokes-four-1forms-and-forensic-audit/NOTE.md`.

## Key Findings

1. **Four Universal Zero-Curl Discrete 1-Forms Unify & Collapse the Entire Paper:**
   - Every product-sum identity in `arXiv:2611.41587v1` (unrestricted, finite $q$-binomial, distinct, and self-conjugate) is a discrete path integral of one of four closed 1-forms on $\mathbb{Z}^2$: $\omega(W,H;z,q)$, $\omega^{(N,M)}(W,H;q)$, $\eta(s,h;z,t,q)$, and the new finite-box distinct form $\eta^{(M)}(s,h;z,t,q)$.
   - Formalized the **Abstract Discrete Stokes / Exactness Theorem** on $\mathbb{N}^2$ and all four symbolic zero-curl plaquette identities in Lean 4.36.0 (`0 sorry`, `0 warnings`, `0 Classical.choice`).
   - Collapses Theorem 3.7 from a 4-fold infinite sum with $q$-binomials and 6 auxiliary functions to a single 1-fold finite-block sum, removing the $\beta_2 \ge \beta_1$ restriction and handling arbitrary $f_1(a)\gtrless f_2(a)$ and plateaus.
2. **All-Degree $k \ge 2$ Self-Conjugate $q^{s^k}$ Identity & Higher-Order Euler Pentagonal Family:**
   - Proved $h_s = (s^{k-1}-s)/2 \in \mathbb{N}_0$, $\Delta_k(s) = ((s+1)^{k-1}-s^{k-1}-1)/2 \in \mathbb{N}_0$, and $s + 2(s h_s + \binom{s}{2}) = s^k$ for all $s \ge 1, k \ge 2$, yielding a zero-inner-sum $(z,q)$ self-conjugate $q^{s^k}$ family for all even and odd $k \ge 2$ (recovering Sylvester at $k=2$, repairing/collapsing/$z$-lifting line 816 at $k=3$, and collapsing Thm 3.5 at $k=4$), plus a zero-inner-sum higher-order Euler pentagonal family for $(q;q)_\infty$.
3. **Forensic Audit Certifies Four Genuine Bugs & Three Typos:**
   - **Thm 3.7 Bug 1A:** Case-2 $z$-asymmetry fails whenever $f_1(a) < f_2(a)$ (`f_1=s, f_2=s^2, a=2, z=2` gives `758` vs `746` at $q^8$, exact `+12` error from `742` vs `730`).
   - **Thm 3.7 Bug 1B:** Plateau failure when $f_1(s+1)=f_1(s)$ (`f_1=1, f_2=s` fails at $q^2$: `3` vs `2`; `f_1=\lfloor(s+1)/2\rfloor, f_2=s^2` fails at $q^6$: `10` vs `11`).
   - **Unnumbered Self-Conjugate $q^{s^3}$ Theorem (line 816) Bug 2:** $\alpha(s,t) = (\min(\beta(s)+2t-1,\beta(s+1))-1)/2$ is a **half-integer** for every $s\ge 1, 0\le t\le s$ (e.g. $-1/2$ at $s=1,t=0$); repaired to $(\min(\beta(s)+2t,\beta(s+1))-1)/2 = \frac{s(s-1)}{2}+\min(t,s)$.
   - **Thm 3.6 Bug 3:** Swapped upper limit $\beta(N,M)$ (and missing floor) drops higher cubes (`(k,M,N)=(3,10,3)` gives `9` vs `10` at $q^8$; `(3,9,4)` gives `17` vs `18` at $q^{27}$).
   - **Typos:** Thm 3.3 proof line 519 (`zq^{s^k}` vs `zq^{s^{k-1}}`), Thm 3.5 line 677 (missing `=`), Cor. 4.1 line 970 (missing `z` on LHS).

## Verification
- **Python:** `verify_durfee_cubes_discrete_stokes.py` (`AST_AUDIT: 0/0/0 PASS`, `SHA256-16: 3dde1706b7af7011`, `OVERALL: ALL PASS`).
- **Lean 4.36.0:** `DurfeeCubesDiscreteStokes.lean` (4/4 theorems, 1 `[propext]`-only + 3 `[propext, Quot.sound]`, `0 sorry`, `0 warnings`, `0 Classical.choice`, `3.48s`).
