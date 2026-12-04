# Sweep #5168 — Crossing Numbers in the Annulus Revisited (6,100-Theorem Milestone) (`arXiv:2612.05732`, Cycle #357)

- **Date:** 2026-12-04
- **Paper:** *Crossing Numbers in the Annulus Revisited*, `arXiv:2612.05732` (`math.CO`)
- **Contribution:** [#5022 — `contributions/2026-12-04_annulus_crossing_revisited/NOTE.md`](../contributions/2026-12-04_annulus_crossing_revisited/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-04-5193` | **Lemma ID:** `LEM-2026-12-04-333315717`
- **Verification:** **CLEAN PASS** — Pure-stdlib zero-float Edmonds-Karp min-cut flow verifier + active-edge averaging untangler proving pcr=cr + Partition eq:partition-cost verifier (SHA-256 `3a86cb9908a1ce23c541e21e106faadb6b4b098f414d6b61148edbe5865de4de`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
- **Single Min-Cut Reduction (`Proposition 3.2`, `eq:cut-cost`, `eq:adjacent-cut-cost`)**: Exhaustively verified binary shift encoding across all $3^m$ shifts (`729` checks over weighted P/A/N graphs), confirmed Edmonds-Karp recovers global $\min\operatorname{cr}(\delta)<C$, and verified $\operatorname{cr}_\delta=|\operatorname{scr}_\delta|$ across `294` checks.
- **Proof of $\operatorname{pcr}(G)=\operatorname{cr}(G)$ (`Lemmas 4.1–4.5`, `Theorem 1.2`)**: Executed active-edge averaging untangling on multi-shift matchings (`kappa <= 5`), checking `108` Crossing Triangle inequalities, unique-side corollary, $\kappa$-reduction, $\sum\Delta(e)\le 0$, and full reduction to $\kappa\le 1$ with $\operatorname{cr}(\delta^*) = \operatorname{pcr}(\delta^*) \le \operatorname{pcr}(\delta_0)$.
- **Weak NP-Hardness of Weighted Odd Crossing Number (`Section 5`, `eq:partition-cost`)**: Verified $\operatorname{ocr}(\delta)=\frac{T^2}{4}-\frac{Q}{2}+(X-\frac{T}{2})^2$ across all 80 parity assignments of YES/NO `Partition` instances.
