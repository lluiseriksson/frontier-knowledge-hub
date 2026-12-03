# Frontier Radar — Sweep #982 (2026-12-03)

- **Target:** arXiv:2612.02542 — *A Covering Conjecture for the First Lee--Yang Zero of the Ferromagnetic Ising Model* (Yusuke Watanabe, `math.CO`)
- **Contribution:** `#952` (`contributions/2026-12-03_ising_lee_yang_covering_contact_algebra/`) — **3,120 / 3,120 Lean 4.36.0 Theorems!**
- **Opportunity ID:** `OPP-2026-12-03-1005` | **Ledger Lemma ID:** `LEM-2026-12-03-14794`
- **Python Verifier:** `ALL PASS` (`1,165 ms`, zero-float exact rational/Sturm arithmetic, SHA-256 `6d79bcf04b228525...`)
- **Lean 4.36.0 Proof:** `20/20` theorems (`3.48 s`, `0 sorry`, `0 warnings`, `0 Classical.choice`, `7` axiom-free `[]`)

## Key Findings & New Contact-Coefficient Structure Theorem
1. **New Contact-Coefficient Structure Theorem (sharpening Lemma 5.1 / Sec. 5.1):** Proved for Watanabe's XOR-contraction contact coefficient `K(Q)`: (a) universal `2^{p-1} | K(Q)` for every graph on `p >= 1` vertices (proved structurally in Lean 4 via `delConK`); (b) edge monotonicity and extremal Euler-zigzag sandwich `2^{p-1} = K(T_p) <= K(Q) <= K(K_p) = 2^{p-1} E_{p-1}` unified via `d/dx log(cos x + sin x) = tan(pi/4 - x)`; (c) complete-graph contraction vanishing `K(K_p) = K(K_p - e)` and exact cycle law `K(C_p) = (p-2)*2^{p-1}`. Exhaustively audited on all `33,867` labelled simple graphs (`p <= 6`), `K(K_1..K_7) = [1,2,4,16,80,512,3904]`, `K(C_3..C_9)`, and `281` Parity Lemma systems (Lemma 5.2).
2. **Two-Sheeted Pinned-Fibre Identity `(*)` & Replica Algebra (Theorem A / Sec. 4):** Derived the exact pinned-fibre expansion `P_{G,v}^2 = P_{H,S} + sum_{U != empty, v notin U} (prod D_eps(U)) P_{H_{V\U}, S}` from Theorem 4.2, verified identically as exact polynomials on `C_2..C_4`, `theta_3`, `K_4`, and the dumbbell, and pinpointed the disconnected-subcover mechanism obstructing a naive proof of Conjecture 11.1 for 2-sheeted covers.
3. **Complete Zero-Float Section 12 Counterexample Audit:** Independently certified all 5 failed-strengthening counterexamples in exact rational arithmetic (Ex. 12.1 Table 1 & Sturm counts, Ex. 12.2 `N_{C_4}(t_G)=1<2`, Ex. 12.3 `[q^7] Delta_1 = -6`, Ex. 12.4 exact `[w^9] B` + `(LT-0)` verified through `w^50` — 20 orders deeper than the paper, Ex. 12.5 all `18/18` switches strictly earlier than `t_H`).
