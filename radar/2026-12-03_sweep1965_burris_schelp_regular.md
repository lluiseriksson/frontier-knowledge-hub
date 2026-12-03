# Sweep #1965 — Asymptotic Burris–Schelp Conjecture for Regular Graphs (`arXiv:2611.40105`)

- **Date (UTC):** 2026-12-03T21:13:20Z
- **Contribution:** `#1909` (`contributions/2026-12-03_burris_schelp_regular/`)
- **Opportunity / Lemma IDs:** `OPP-2026-12-03-1988` / `LEM-2026-12-03-333315601`
- **Paper:** Sebastian Czerwiński, *An asymptotic version of the Burris–Schelp conjecture for regular graphs of fixed degree* (`arXiv:2611.40105`, `math.CO`).
- **Verification:** Pure-stdlib zero-float exact algorithmic & algebraic Python (`28 ms`, `OVERALL: ALL PASS`, SHA-256 `61afce2eeff8df5d5976b22561b3f93c7c0c17f42115ffc6fe3654f29ce83960`) + **20/20** constructive Lean 4.36.0 theorems (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`, `5` axiom-free `[]`).
- **Key Contributions:**
  1. **NEW Exponential-to-Linear Improvement of `Lemma 7` (`T1`–`T7`):** Replaced Czerwiński's factorial entropy-compression constant $C_* = (d+1)(4d! + 2(d-1))$ with the **LINEAR bound $C_*^{\mathrm{new}}(d) = 7d - 2$** via generating-function weighting at $t = 1/(dM)$ and $q! \le d^{q-1}$ (`d=2: 30->12` exact AM-GM, `d=4: 510->26`, `d=10: 159.7M->68`), reducing nibble stages from $\Theta((d!/\varepsilon)^2)$ to $\Theta((d/\varepsilon)^2)$!
  2. **Full `Algorithm 1` Forward/Backward Implementation:** Verified 100% lossless bijective recovery of input color sequences across all 4 record types (`Success`, `Type 1`, `Type 2 b=0`, `Type 2 b=1`) AND completed proper vertex-distinguishing edge-colorings on `C_6, K_{3,3}, Q_3, Petersen, K_5`.
  3. **Complete Formal Audit (`T8`–`T20`):** Verified `Lemma 4` line-graph distance-$\le 2$ bound $2d(d-1)$ (exact tightness `12` on every edge of Petersen), falling-factorial stage survival $(a-r)(a)_r = a(a-1)_r$, Burris–Schelp $(k)_d < k^d$, block partitions, and all `Lemma 7` accounting laws.
