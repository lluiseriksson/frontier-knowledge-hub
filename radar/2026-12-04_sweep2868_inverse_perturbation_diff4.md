# Sweep #2868 — Complete Proof of Open Problem 5 (Differential Spectrum of $x^{-1}+ax^5$) & Exact Kloosterman Spectrum of $x^{-1}+bx^3$ (`arXiv:2612.04615`)

- **Date:** 2026-12-04
- **Paper:** Marco Calderini, *On the Differential 4-Uniformity of Polynomial Perturbations of the Inverse Function*, `arXiv:2612.04615` (`math.NT` / `cs.CR`)
- **Contribution:** [#2793 — `contributions/2026-12-04_inverse_perturbation_diff4/NOTE.md`](../contributions/2026-12-04_inverse_perturbation_diff4/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-04-2891` | **Lemma ID:** `LEM-2026-12-04-333315624`
- **Verification:** Pure-stdlib zero-float Python verifier `OVERALL: ALL PASS` (`208 ms`, SHA-256 `3c43d27afe6a7a2d366bf9815e89d3a4ddc03f41d14f7ad461830318bb9ced01`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`, `7` axiom-free).

## Key Advances
1. **SOLVED Open Problem 5 (Remark 7.5 Conjecture):** Complete 10-line bijective proof for ALL odd $m \ge 3$ and $a \in \mathbb{F}_{2^m}^*$ that the differential spectrum of $x^{2^m-2}+ax^5$ is $\omega_4 = 2^{m-2}(2^{m-1}-1)$, $\omega_2 = 2^{2m-2}$, $\omega_0 = 2^{m-2}(5\cdot 2^{m-1}-3)$ (via $\binom{S_0}{2} \xrightarrow{\sim} c = s_1 s_2(s_1+s_2+1) = \alpha^{-6}$ + special $\Tr(c)=0$ count; verified on $m=3,5,7,9$).
2. **NEW Exact Kloosterman Differential Spectrum of $x^{2^m-2}+bx^3$ (ALL $m \ge 3$, even & odd unified):** $\omega_6 = (q-5-2\epsilon+\mathcal{K})/8$, $\omega_4 = (q^2-5q+11+2\epsilon-3\mathcal{K})/8$, $\omega_2 = (2q^2+3q-7+2\epsilon+3\mathcal{K})/8$, $\omega_0 = (5q^2-7q+1-2\epsilon-\mathcal{K})/8$ ($\epsilon = (-1)^m$), recovering $\mathcal{K} \equiv 5+2(-1)^m \pmod 8$ and verified on $m=3..8$.
3. **Complete Audit:** Verified Proposition 7.4(3) on $\mathbb{F}_{16}$, Table 2 ($m=4,5,6$), all 10 Table 1 columns in exact integer arithmetic, 38 Section 8 table entries, and `28,861` + `922` $\mathbb{F}_{32}$ algebraic checks.
