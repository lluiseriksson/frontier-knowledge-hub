# Sweep #370 — Autonomous Formalisation of Finite-Dimensional Quantum Mechanics (AxQM): Sharp Zero-Axiom Lean 4 Refutations Completing Extended Data Table 1 (Ex. 5.26, Ex. 12.9 Exact Crossing, Thm. 5.3, Ex. 4.11) (`arXiv:2612.02353`)

- **Date (UTC):** 2026-12-02T17:16:26Z
- **Original author(s):** Weichen Winston Yin, Jacob M. Taylor, Dirk R. Englund & Frank H. L. Koppens (Axiomatic AI / ICFO / MIT) ([arXiv:2612.02353](https://arxiv.org/abs/2612.02353))
- **Contribution:** `contributions/2026-12-02_axqm-autonomous-qm-formalisation-sharp-zero-axiom-nielsen-chuang-refutations` (#352)
- **Verification:** Python `0/0/0` (`f25355ec970ba81c`), Lean 4.36.0 `5/5` (`0 Classical.choice`, `4` axiom-free)
- **Key verified results:**
  - **Filling Missing Formal Refutation of Ex. 5.26 (ZERO-AXIOM):** certifies directly in the Lean 4 kernel that the diagonal `D = {(0,0),(1,1)} <= Z_2 x Z_2` is a subgroup equal to NO product `H_1 x H_2` of subgroups of `Z_2` (closing Table 1's 'None; result proved for split subgroups').
  - **Sharpening Ex. 12.9 ('Refutes p = 1 only') to Exact Pure-`Q` Crossover Bracket (ZERO-AXIOM):** certifies `H_2(7729/10000) > 7729/10000` and `H_2(7730/10000) < 7730/10000`, rigorously pinning the BEC-vs-BSC capacity crossing `p_* in (0.7729, 0.7730)`!
  - **Zero-Axiom `N = 21` Unit Audit (Thm. 5.3) & 2-Line Rodrigues Obstruction (Ex. 4.11):** certifies exact `6/12 = 1/2 < 3/4` units in `(Z/21Z)*`, constructive Bloch bound `R_{zz} = (16 + 9 cos gamma)/25 >= 7/25 > -1`, `gcd(63, 19)=1` vs `gcd(63, 91)=7` (Ex. 5.18), and Kraus completeness violation `1 + gamma > 1` (Ex. 8.23).
