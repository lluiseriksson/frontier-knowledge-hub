# Sweep #631 — Tărnăuceanu (`arXiv:2612.03420`): Sum of Element Orders Audit — 5 Bugs Found, Parts (a)–(c),(e) Repaired & Fatal Part (d) Gap Exposed (2,500 Lean Milestone!)

- **Contribution:** `#615` (`contributions/2026-12-03_sum_element_orders_audit/`)
- **Opportunity / Lemma IDs:** `OPP-2026-12-03-654` / `LEM-2026-12-03-14763`
- **Target Paper:** Marius Tărnăuceanu, *On a problem regarding the sum of element orders of finite non-cyclic groups* (`arXiv:2612.03420`)
- **Exact Verifier:** `verify_sum_element_orders_audit.py` (`OVERALL: ALL PASS`, `1.149s`, zero floats, SHA-256 `0d7bd17f80fae307a2cbb283d6618e2626badde17f8bb7ae9bf2ceee73c3a781`)
- **Lean 4.36.0 Proof:** `SumElementOrdersAudit.lean` (20/20 theorems, `0 sorry`, `0 warnings`, `0 Classical.choice` — **2,500 / 2,500 Streak Milestone!**)

## Five Genuine Mathematical Errors Found & Certified
1. **Line 113 False Formula for $M(2^n)$:** Paper claims $\psi''(M(2^n))=1/2^n$. Proved universally that $\psi''(M(2^n)) = \psi''(C_2 \times C_{2^{n-1}}) = (2^{2n}+5)/(3\cdot 2^{2n})$ (`87/256` vs `1/16` at $n=4$, limit `1/3` vs `0`); repaired Parts (a)–(c) since `87/256 < 13/36 < 27/64 < 7/16`.
2. **Line 154 Inverted $2$-Adic Parity Law:** Paper claims reduced denominator of $\psi''(C_m)$ for odd $m>1$ is always even. Proved universally that BOTH numerator and reduced denominator are ALWAYS ODD (repairs $Q_8\times C_m$ via even numerator `124/243` and $S_3\times C_k$ via even denom `31/52`, while exposing the fatal gap $(C_2\times C_2)\times C_m \iff \psi''(C_m)=31/63$ where both are odd!).
3. **Line 79 Refuted Obstruction Example:** $S_3 \times C_n$ ($\gcd(6,n)=1 \iff \psi''(C_n)=211/1300$) actually has ZERO solutions (even denominator `1300`); genuine odd/odd examples are $(C_2\times C_2)\times C_n \iff 211/1575$ and $A_4\times C_n \iff 211/775$.
4. **Lines 155–156 False Sylow-$p$ Congruence & 5 Minimal Supersolvable Counterexamples:** Refuted $v_p(o(y))\le a-1$, $\psi(G)\equiv\psi(P)\equiv p^{2a-1}+1 \pmod{p^2}$, and $p^2 \mid \mathrm{denom}(\psi''(G))$ via $C_5\times C_3^2$ (`7/27`, $v_5=0$), $C_5\times(C_7\rtimes C_3)$ (`17/105`, $25\nmid 105$), $C_7\times C_3\times C_2^3$ (`215/1344`, $49\nmid 1344$), $C_7\times C_3\times C_2^2$ (`43/144`, $v_7=0$), and $C_5\times C_2^3$ (`315 mod 25 = 15 != 21 != 6`).
5. **Line 106 Arithmetic Typo:** $f(3)=25/61$ (not `13/61`); repaired Part (a) bound `175/549 < 13/36 < 7/16`.
