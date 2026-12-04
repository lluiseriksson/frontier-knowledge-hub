# Sweep #4677 — IRIS: State Distinguishability on von Neumann Algebras & Relative Entropy (`arXiv:2612.05431`, Cycle #303)

- **Date:** 2026-12-04
- **Paper:** Markus B. Fröb & Gandalf Lechner, *IRIS: State distinguishability on von Neumann algebras and axiomatic characterisations of relative entropy*, `arXiv:2612.05431` (`math-ph`)
- **Contribution:** [#4575 — `contributions/2026-12-04_iris_von_neumann_entropy/NOTE.md`](../contributions/2026-12-04_iris_von_neumann_entropy/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-04-4700` | **Lemma ID:** `LEM-2026-12-04-333315663`
- **Verification:** Pure-stdlib zero-float exact verifier `OVERALL: ALL PASS` (`40 ms`, SHA-256 `792c2463bbef7d762f40c594b97ea2538bf8f545a3893ef9831ad57d2fcb1670`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Formalized Contributions
1. **Finding F1 — Sign Contradiction in Corollary 3.4(c) Proof (Line 1383 vs Eq. (3.15) Line 1349) (`T1`–`T2`):** Eq. (3.15) on line 1349 (`+(2+\nu(\{1\}))(\varphi_2(1)-\varphi_1(1))`) is exact, whereas proof line 1383 prints `+(2+\nu(\{1\}))(\varphi_1(1)-\varphi_2(1))` without negating when isolating $D_f(\varphi_2,\varphi_1)$ (gap $2(2+\nu(\{1\}))(\varphi_2(1)-\varphi_1(1))$ on unnormalized weights).
2. **Finding F2 — Dimensional Typo in Lemma 4.6 (Line 1850) & Minor Manuscript Typos (`T3`–`T8`):** Line 1850 writes $U_n(x):=(x_1,x_2,\dots,x_2)$ ($n$-tuple), which cannot inhabit $(\mathbb{C}^2)^{\otimes n}\cong \mathbb{C}^{2^n}$ for any $n \ge 3$ ($n < 2^n$). Repaired form $U_n(x_1,x_2)=x_1 e_1^{\otimes n}+x_2(\mathbf{1}_{2^n}-e_1^{\otimes n})$ satisfies $q_1^{\otimes n}\circ U_n=q_1$ and $q_t^{\otimes n}\circ U_n=q_{t^n}$ ($n=1\dots 6$). Also flags $M_n(\mathbb{C})\to M_2(\mathbb{C})$ (Ex. 3.3 line 953) and effect cone vs projection lattice (Lem. 4.3 line 1643).
3. **Comparison Regions, Fidelity Separation & Petz-vs-Integral $\chi^2$ Gap (`T9`–`T20`):**
   - Exact Minkowski equivalence $\frac{1}{2}P_{(1/2,0)}+\frac{1}{2}P_{(0,1/2)}=\frac{1}{4}P_{(1,0)}+\frac{3}{4}P_{(1/3,2/3)}$ (line 344), $v_{a,b}$ first-moment identity (line 2068), 3-Dirac identity (line 2115), and Radon uniqueness kernel (line 2142).
   - Example 3.3 fidelity separation $\varphi_1(a_\epsilon)\varphi_2(a_\epsilon^{-1})=(s+\epsilon(1-s))^2 < s$.
   - Theorem 3.6 exact separation on $M_2(\mathbb{Q})\oplus\mathbb{Q}$ ($a=1,b=3,\epsilon=1/10$): $\delta_\epsilon S_{\chi^2}=10/99$ vs certified envelope $\delta_\epsilon D_{\chi^2}\le 220363/2400000$ (gap $\ge 728021/79200000 > 1/125$), plus Prop 4.4 normalization.
