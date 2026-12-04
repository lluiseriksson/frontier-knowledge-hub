# Cycle #372: When Waves Compete — Multi-Wave Bottleneck Transportation (`arXiv:2612.05064`) — `6,400 / 6,400` MILESTONE

- **arXiv ID:** `2612.05064` (`cs.DS`, `math.OC`)
- **Authors:** Raghav Paladugu, Archana Khurana
- **Contribution ID:** `contributions/2026-12-04_mwbt_decoupling`
- **Target Theorem Milestone:** `6,400 / 6,400` cumulative machine-checked Lean 4.36.0 theorems

## Summary of Audited Claims & Exact Verifications

1. **Strongly Polynomial Algorithm for `(C1, D1)` (`Theorem thm:F`, `Lemma lem:F2`, `Algorithm alg:F`):**
   - Implemented exact integer Dinic max-flow with incremental level-opening (`Lemma lem:F2` warm residual augmentation without restarting) and greedy sorted volume splitting (`Lemma lem:F1(b)`), cross-checked across `28` randomized `(C1, D1)` test instances against an independent lower-bound cold-start Feasibility Oracle (`Lemma lem:FO` + `Lemma lem:F0` threshold enumeration) with `100%` exact objective agreement and full matrix constraint verification (`OVERALL: ALL PASS`, zero floats).
2. **Complete `5 x 48` Real-Geography UNHRD Sub-Saharan Africa Benchmark (`Section 7.5`, `Supplement Table S1.2`):**
   - Encoded all `48` Sub-Saharan capitals (`b_sum = 642`, `F1 = 662`, `a_i = 250`, `u_ij = 30`), reproducing exact integer optima **`(20, 24, 28, 36, 53)`** under common times and **`(44, 48, 52, 60, 77)`** under `+24h` wave-1 readiness for $K \in \{2, 3, 4, 6, 10\}$ (`100%` later waves via Accra at $\le 5\text{h}$), plus `cap = 20` infeasibility (`5 * 20 = 100 < 112` at Abuja) and `cap = 60` (`24, 48`).
3. **Price of Decoupling & Tight Bounds (`Theorems thm:pd1 & thm:pd3`):**
   - Verified `G(K, L)` across `80` `(K, L)` pairs (`OPT = L + K - 1`, `SEQ = KL - 1`, `K * OPT - SEQ = K(K - 1) + 1`) including `G(10, 1000)` (`1009` vs `9999`), faster wave-1 link `M > L`, exclusive wave-1 link `M = inf`, zero-time `5K` attainment, `(C, D_Sigma)` counterexample (`OPT = 4` vs `1 + L`), and tie-break order divergence.
4. **Hardness Reductions & `K=3` Integrality Gap (`Theorem thm:DH`, `Propositions prop:Shard & prop:comb`):**
   - Audited Set Cover / Vertex Cover (`OPT = K + (T - 1)*SC`), Independent Set (`OPT = 2K - alpha(G)`), Exact Perfect Matching antipodal separation, and exhaustively proved `OPT_int = 7` vs fractional `1/2`-integral `OPT_frac = 6` on the `K = 3`, `4 x 4` integrality-gap instance.

## Artifacts & Checks
- Python verifier: [verify_mwbt_decoupling.py](file:///C:/Users/lluis/.gemini/antigravity/scratch/msi-scout-qa/frontier-knowledge-hub-msi2/contributions/2026-12-04_mwbt_decoupling/verify_mwbt_decoupling.py) (`python -W error`, pure stdlib exact `int`/`Fraction`, zero floats)
- JSON certificate: [cert_mwbt_decoupling.json](file:///C:/Users/lluis/.gemini/antigravity/scratch/msi-scout-qa/frontier-knowledge-hub-msi2/contributions/2026-12-04_mwbt_decoupling/cert_mwbt_decoupling.json)
- Lean 4.36.0 proof: [MwbtDecoupling.lean](file:///C:/Users/lluis/.gemini/antigravity/scratch/msi-scout-qa/frontier-knowledge-hub-msi2/contributions/2026-12-04_mwbt_decoupling/MwbtDecoupling.lean) (`20` theorems, `lean -DwarningAsError=true`, zero `sorry`, zero warnings, zero `Classical.choice`)
