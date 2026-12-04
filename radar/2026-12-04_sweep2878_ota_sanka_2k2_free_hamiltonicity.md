# Sweep #2878 — Exact Path-Cover Dichotomy, Chvátal Extremal Family $G_\ell$ & Sharpness Audit of the Ota–Sanka Conjecture Proof (`arXiv:2612.05315`)

- **Date:** 2026-12-04
- **Paper:** Ao Fan and Ruifang Liu, *A proof of the Ota-Sanka conjecture on Hamilton cycles*, `arXiv:2612.05315` (`math.CO`)
- **Contribution:** [#2803 — `contributions/2026-12-04_ota_sanka_2k2_free_hamiltonicity/NOTE.md`](../contributions/2026-12-04_ota_sanka_2k2_free_hamiltonicity/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-04-2901` | **Lemma ID:** `LEM-2026-12-04-333315634`
- **Verification:** Pure-stdlib zero-float exact verifier `OVERALL: ALL PASS` (`32 ms`, SHA-256 `ffc3f573c6a8e25d26884ebcd2a19593be94945be77a43e21ccb337d95e2ff9d`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Advances & Audit
1. **Exact Path-Cover Dichotomy for $K_r$-Free $2K_2$-Free Graphs with FPM (Sharpening Lemma 2.4):** Proves $\mathrm{pc}(J) = 1$ (Hamilton path!) ALWAYS at $r = 3$ (chain graphs + $C_5$ blow-ups, `240/240` constructively verified), proves Lemma 2.4's $\mathrm{pc}(J) \le 2$ at $r = 4$ is **SHARP** via the 6-vertex net graph $S_3$, and certifies the general $(r-1)$-sun family $\mathrm{pc}(S_{r-1}) = \lceil (r-1)/2 \rceil$ for $r = 3..7$.
2. **Exact Certification of Chvátal's Extremal Split Family $G_\ell$:** Proves $\tau(G_\ell) = \frac{3\ell}{2\ell+1} < \frac{3}{2}$ (minimizer at $b=2\ell$; exhaustively verified across all `15`, `127`, `1,023` cuts for $\ell=1,2,3$) and non-Hamiltonicity ($2\ell+1 > 2\ell$ + Held–Karp DP for $G_1, G_2$).
3. **Sharpness of Lemma 2.5 (`lem:ports`) & Sub-Threshold $K_4$-Exclusion:** Certifies exact Hamming 4-tuple transition (`m=4`: `24` isolated components, `0` edges vs `m=5`: `1` connected component), tight odd-$w$ obstructions hitting $|E_i|=(w+3)/2$, sub-threshold $K_4$-exclusion $t > 3/2 - 4/\alpha$ (including all 1-tough graphs with $\alpha \le 7$), and constructive Lemma 2.1 stitching (`150` graphs).
