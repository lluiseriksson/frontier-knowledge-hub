# Autonomous Formalisation of Finite-Dimensional Quantum Mechanics (`AxQM`): Sharp Zero-Axiom Lean 4 Refutations Completing Extended Data Table 1 (arXiv:2612.02353)

- **Target paper:** Weichen Winston Yin, Jacob M. Taylor, Dirk R. Englund & Frank H. L. Koppens, *"Autonomous formalisation of finite-dimensional quantum mechanics grounded in axiomatic foundations"* ([arXiv:2612.02353](https://arxiv.org/abs/2612.02353)), Axiomatic AI / ICFO / MIT.
- **Original author attribution & separation of contributions:**
  - **Original results by Yin, Taylor, Englund & Koppens (2026):** First autonomous textbook-scale Lean 4 formalisation of finite-dimensional quantum mechanics (505/509 items of Nielsen & Chuang, 9,742 declarations, 6-layer postulate-grounded architecture + `AxQM` 1,019-task benchmark) and identification of 24 textbook errors + 4 ambiguities in Extended Data Table 1.
  - **Our independent sharp zero-`Classical.choice` / zero-axiom refutations closing Table 1's remaining gaps:**
    1. **Ex. 5.26 (Filling the Missing Formal Lean Refutation — `nc_ex_5_26_diagonal_nonsplit_subgroup_cert`, ZERO-AXIOM):** In Table 1, Ex. 5.26 had "None; result proved for split subgroups". We prove directly in the Lean 4 kernel that the diagonal $D = \{(0,0), (1,1)\} \le \mathbb{Z}_2 \times \mathbb{Z}_2$ is a valid subgroup equal to no product $H_1 \times H_2$ of subgroups of $\mathbb{Z}_2$.
    2. **Ex. 12.9 (Sharpening "Refutes $p = 1$ only" to the Exact Crossover Interval — `nc_ex_12_9_bec_bsc_crossover_cert`, ZERO-AXIOM):** Pure-$\mathbb{Q}$ `atanh` series + ZERO-AXIOM Lean 4 kernel proof certifying $H_2(7729/10000) > 7729/10000$ and $H_2(7730/10000) < 7730/10000$, rigorously bracketing $p_* \in (0.7729, 0.7730)$ where BEC capacity $1 - p$ crosses BSC capacity $1 - H_2(p)$.
    3. **Thm. 5.3 ($N = 21$ Exact Unit Audit — `nc_thm_5_3_n21_exact_unit_count_cert`, ZERO-AXIOM):** Kernel verification across all 12 units of $(\mathbb{Z}/21\mathbb{Z})^\times$ certifying exactly $6/12 = 1/2 = 1 - 2^{-(m-1)} < 3/4 = 1 - 2^{-m}$.
    4. **Ex. 4.11 (`nc_ex_4_11_nonorthogonal_axes_obstruction`), Ex. 5.18 & Ex. 8.23:** Constructive 2-line Rodrigues Bloch-entry proof $R_{zz} = (16 + 9\cos\gamma)/25 \ge 7/25 > -1$ ruling out Pauli-$X$, plus kernel checks of $\gcd(63, 19) = 1$, $\gcd(63, 91) = 7$, and Kraus completeness violation $1 + \gamma > 1$.

## Verification Ledger
- **Python (`verify_axqm_nielsen_chuang_errata.py`):** pure stdlib, zero float (`AST_AUDIT: 0/0/0`), `OVERALL: ALL PASS`.
- **Lean 4.36.0 (`AxQMNielsenChuangErrata.lean`):** `lean -DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`, `5/5` theorems (`4` ZERO-AXIOM!).
