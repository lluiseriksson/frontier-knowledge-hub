# Frontier Radar — Sweep #988: Anchor Gram Symbolic Dynamics, Baseline Exact Solution & Audit (`arXiv:2612.01871`)

- **Date:** 2026-12-03
- **Paper:** Kirill V. Kapitonets, *Statistics of Riemann Zeta Zeros on Special Anchor Gram Intervals* ([arXiv:2612.01871](https://arxiv.org/abs/2612.01871), `math.NT`)
- **Contribution:** `#958` — [`contributions/2026-12-03_anchor_gram_symbolic_dynamics_audit/NOTE.md`](../contributions/2026-12-03_anchor_gram_symbolic_dynamics_audit/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-03-1011` | **Ledger ID:** `LEM-2026-12-03-14800`

## Key Verified Deliverables

1. **Unconditional 2-Bit De Bruijn Automaton & Telescoping Conservation Law:** Proved for all finite binary sequences that $A_4(A_3^*)A_1(A_2^*)A_4$ has exact 8 allowed / 8 forbidden transitions and $\#A_4 - \#A_1 = s_{\text{end}} - s_{\text{start}} \in \{-1,0,+1\}$ (`32,764` sequences, `360,456` transitions).
2. **NEW Distribution-Free Baseline Closed Form & Centering-Mismatch Audit:** Evaluated Sec. 3 integrals in exact closed form ($\pi_1=(1-2p)^2$, $\pi_2=\pi_3=2p-3p^2$, $\pi_4=2p^2$, unique crossing $p^*=1-1/\sqrt{2}$ with $\pi_1(p^*)=3-2\sqrt{2}<1/4$), and diagnosed the $\pm 1/2$ centering mismatch (truly centered Uniform$[-a,a]$ gives $P(D)>1/2$ and $\pi_1<\pi_4$ strictly).
3. **NEW Asymmetric 4-State Markov Stationary Theorem:** Proved $\pi_1=\pi_4$ unconditionally for all $(q_+,q_-)$, while $\pi_2=\pi_3 \iff q_+=q_-$.
4. **Exact Regression, Table 1 & Korolev Audit:** Caught exact algebraic-elimination vs OLS discrepancy ($737/226\approx 3.261$ vs `3.21`; $1-4\cdot 0.213=0.148$ vs `0.147`), verified all `9` Table 1 rows + Korolev's $\varkappa(2k)=(2k)!/k!$.
5. **Verification:** Python `ALL PASS` (`306 ms`, SHA-256 `c544667cfe7d23795d56d0009a91d9006a1cc7e1822707ec8b2e812790415fa2`) + Lean 4.36.0 `20/20` (`2.10 s`, `0 sorry`, `0 warnings`, **`0 Classical.choice`**, `5` axiom-free `[]`).
