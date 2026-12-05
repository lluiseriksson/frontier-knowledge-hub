# Cycle #435 — Critical Loop Models, Temperley–Lieb Algebras & Jones–Wenzl Projectors (`arXiv:2612.04696`)

**Author:** Paul Roux (ENS Paris / IPhT CEA Saclay)  
**Domain:** `math-ph` (2D Critical Loop Models, Conformal Field Theory, Temperley–Lieb & Deligne Categories)  
**Deliverables:**
- `verify_critical_loop_tl.py` — Pure-stdlib zero-float non-crossing diagram & regular matrix verifier (`python -W error`, `OVERALL: ALL PASS`)
- `CriticalLoopTl.lean` — 20 constructive zero-dependency Lean 4.36.0 theorems (`0 sorry`, `0 Classical.choice`, `0 Quot.sound`)
- `cert_critical_loop_tl.json` — Deterministic SHA-256 certificate (`731872fe4a918c1f552c1a7c0d0fd63358df28c979c763a34c4b7f0fac083b78`)

## Audited Results
1. **Planar Temperley–Lieb Algebra `TL_L(n)` & Typo Audit (`Eqs. eq:15, eq:116, eq:117`):**
   - Exhaustively constructed all non-crossing perfect matchings on `2L` points for $L = 1..5$, matching `[1, 2, 5, 14, 42] = \frac{1}{L+1}\binom{2L}{L}` (and flagging the minor LaTeX typo $\binom{2L}{L+1}$ in Eq. `(117)` of the thesis).
   - Built exact diagram-gluing regular matrix representations of `TL_3(n)` (`5x5`) and `TL_4(n)` (`14x14`) across $n \in \{2, 3, 4\}$, verifying all defining relations $e_i^2 = n e_i$, $e_i e_{i\pm 1} e_i = e_i$, and $[e_i, e_j] = 0$ (`|i - j| > 1`).
2. **Join–Detach Isomorphism & Planar/Periodic Jones–Wenzl Projectors (`Eqs. eq:19, jweq, eq:421`):**
   - Verified the FK–Potts morphism $J_i^2 = J_i$, $D_i^2 = Q D_i$, $J_i D_i J_i = J_i$ on `TL_4(sqrt(Q))` (`Q = 4, 9, 16`) and checked planar `P_3^2 = P_3`, $e_1 P_3 = e_2 P_3 = 0$.
   - Constructed the 6D associative quotient algebra `uJTL_2(n, w)` (incorporating non-contractible loop weight $w$ from `eq:20`) and verified exact idempotence $P_{(1, s)}^2 = P_{(1, s)}$, translation eigenvalue $u P_{(1, s)} = (-1)^s P_{(1, s)}$, and contraction kernel $e_1 P_{(1, s)} = e_2 P_{(1, s)} = 0$ for all tested $(n, w)$ pairs.
3. **Chebyshev `U_k(n)` Traces & Cassini Identities:**
   - Proved $U_k(2) = k + 1$ for all $k \ge 0$ constructively in Lean and verified `U_k(3) = F_{2k+2} = [1, 3, 8, 21, 55, 144]` & `U_k(4) = [1, 4, 15, 56, 209, 780]` with Cassini determinants $U_k^2 - U_{k-1} U_{k+1} = 1$.
