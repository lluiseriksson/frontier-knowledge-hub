# Sweep #19264 — Free Polynomial Center Structure & Restricted p-Map of Modular Queer Yangian Y(q_1) (`arXiv:2612.10958`, Cycle #1702)

- **Date:** 2026-12-08
- **Paper:** *The p-center of the modular queer Yangian Y(q_1)*, `arXiv:2612.10958` (`Representation Theory, Superalgebras & Quantum Groups (math.RT, math.QA)`)
- **Contribution:** [#17873 — `contributions/2026-12-08_modular_queer_yangian_p_center/NOTE.md`](../contributions/2026-12-08_modular_queer_yangian_p_center/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-08-19294` | **Lemma ID:** `LEM-2026-12-08-333317061`
- **Verification:** **CLEAN PASS** — python -W error verify_modular_queer_yangian_p_center.py -> CHECKS=207/207, OVERALL: ALL PASS; lean -DwarningAsError=true ModularQueerYangianPCenter.lean -> 20 theorems, 0 sorry, ALL_ZERO_BAD (SHA-256 `96b4da30b362a13f63fd63eb70d4a86e523bb651f5410fe1927d28634e97ad29`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
Exact F_p (p=3,5,7) matrix verification of twisted current Lie superalgebra g = gl_{1|1}[t]^pi supercommutation rules, centrality of {a_{m,+}}, and odd-parity sign structure
Verified restricted p-map indices a_{m,+}^{[p]} = a_{mp,+}, b_{n,+}^{[p]} = b_{np-(p-1)/2,+}, degree conservation, and Artin-Schreier identity prod_{k=0}^{p-1}(u-k) = u^p - u mod p
Formalized p-map exponent matching, odd-index positivity 1 <= np - (p-1)/2, filtration bracket degrees, and Artin-Schreier evaluations across 20 Lean 4.36.0 theorems
