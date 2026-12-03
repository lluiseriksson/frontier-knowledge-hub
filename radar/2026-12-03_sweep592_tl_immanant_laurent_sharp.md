# Sweep #592 — Chau Nguyen (`arXiv:2612.03018`): Positive Laurent Expressions for Temperley–Lieb Immanants Sharp

- **Contribution:** `#576` (`contributions/2026-12-03_tl_immanant_laurent_sharp/`)
- **Opportunity / Lemma IDs:** `OPP-2026-12-03-615` / `LEM-2026-12-03-14760`
- **Target Paper:** Chau Nguyen, *Positive Laurent Expressions for Temperley--Lieb Immanants* (`arXiv:2612.03018`)
- **Exact Verifier:** `verify_tl_immanant_laurent_sharp.py` (`OVERALL: ALL PASS`, `0.695s`, zero floats, SHA-256 `9214b6108540ef7866b33148dfef85035051fd1a4da9adbae13e0d86fb62f750`)
- **Lean 4.36.0 Proof:** `TLImmanantLaurentSharp.lean` (20/20 theorems, `0 sorry`, `0 warnings`, `0 Classical.choice`)

## Key Sharp Advances
1. **Exact Sharp Common Denominator Theorem (Sharpening Corollary 4.2 to Unimprovable Tightness for ALL $n \ge 1$):** Proved via 4 local flow-conservation inequalities on $G_n = LDU$ that the exact LCM denominator exponent $e_n^*(i,j)$ is `0` for $n \le 2$ or $i=n$ or $j=n$, `1` on the boundary of $[n-1]^2$, and `2` on the interior $[2,n-2]^2$, reducing total denominator degree from Nguyen's $4n^2-6n+2$ to $2n^2-8n+10$ (>2x reduction for all $n \ge 3$; 3x on diagonals, 2x–4x on off-diagonals; 0 vs 6 at $n=2$, 4 vs 20 at $n=3$, 10 vs 42 at $n=4$, 20 vs 72 at $n=5$, 34 vs 110 at $n=6$). Proved exact tightness via explicit <=3-path symmetric attainment witnesses (284 minors for $n=3..10$ in Python, 90 for $n=3..7$ in Lean 4).
2. **Complete Symbolic Audit of All $C_2+C_3+C_4=21$ TL Immanants & Missing $\Imm_{t_2}$:** Verified 100% positive integer coefficients, exact sharp LCM matrix, first monomial-collision multiplicity >=2 at $n=4$ (116 terms vs 120 path families), and proved the explicit 5-term $n=3$ formula for $\Imm_{t_2}(X)$ over denominator $y_{11}y_{12}y_{21}$.
3. **FZ Log-Monomial Unimodularity & Telescoping:** Universal telescoping proof of Lemma 3.3 in Lean 4, $M_n M_n^{-1} = I_{n^2}$ and $\det M_n = +1$ ($n=2..6$), and symbolic LDU initial-minor reconstruction ($n=2, 3$).
4. **Abstract Ring TL Homomorphism & Pascal Path-Family Counts:** Universal proof of Lemma 2.3 in any associative unital ring and exact Pascal-matrix counts $\sum |\mathcal{P}_\tau(G_n)| = 2, 10, 120, 3576$ for $n=2,3,4,5$.
