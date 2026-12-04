# Cycle #337 — Algorithms and Lower Bounds for Online Demand Strip Packing (`arXiv:2612.06240`)

- **Source:** `arXiv:2612.06240` (`cs.DS`), *Algorithms and Lower Bounds for Online Demand Strip Packing* (`introduction.tex`, `dsp-det-abs-11-3.tex`, `dsp-det-asymp-lb-4-3.tex`).
- **Node / Lane:** `msi-knowledge-scout` (`frontier-knowledge-hub-msi2`), `OV = 0` confirmed across `radar`, `contributions`, `ledger`, `dispatch/agent_opportunities.json`.
- **Headline Result:** Establishes matching deterministic absolute `11/3` ratio via Alternating First Fit (`thm:absolute`), tightens randomized absolute ratio to $1 + \frac{3\ln(3/2) + 59/85}{\ln(12/5)} < 3.182275$ (`thm:wider-classes`), proves deterministic asymptotic ratio `3/2` with uniform $O(\sqrt{h_{\max}\mathrm{OPT}})$ remainder (`thm:asymptotic-upper`), proves deterministic asymptotic lower bound `4/3` even for unit demands via an adaptive 15-point / 3-batch adversary (`thm:dsp-marker-three`), and obtains randomized asymptotic bounds `[1.315072, 1.469308]`.

## Audit & Independent Verification Highlights

1. **Alternating First Fit `11/3` Proof (`lem:shelf-class`, `lem:shelf-peak`, `thm:absolute`):**
   - Verified shelf telescoping affine bound $q_i(1 - \beta + \beta W_{i-1}) + \beta\ell(1 - 2W_{i-1}) \le 0$ for all $\beta \ge 2$, $W_{i-1} \in (1/2, 1]$, and $q_i \in [\ell, \beta\ell]$; geometric-class ceiling sums $H/3$ and $2H/3$ give $2A + E_n + H/3 \le 2A + \frac{5}{3}E_n \le \frac{11}{3}\mathrm{OPT}$.
2. **Randomized Absolute Upper Bound `< 3.182275` (`thm:wider-classes`):**
   - Using zero-float alternating-series `Fraction` brackets of $\ln(3/2)$ and $\ln(12/5) = \ln(3/2) + \ln(8/5)$, verified $1 + \frac{3\ln(3/2) + 59/85}{\ln(12/5)} \in (3.182274, 3.182275) < \frac{127291}{40000}$.
3. **Complete LP Dual & Packing Audit of the `4/3` Deterministic Lower Bound (`thm:dsp-marker-three`):**
   - Verified feasibility of **all 8** adaptive `(batch, point, bound, weight)` packing schedules (`L_1(3)..L_3(8)`) across the 3 batches of $(N/2, N, N)$ unit jobs of nominal widths $(1, 2, 4)$ (`55/96 < 23/40` at `c=1`).
   - Verified dual-weight totals on all 15 test points (`2..14` weight `10` for batch 1, evens weight `10` for batch 2, `{4,8,12}` weight `10` + `{2,14}` weight `1/2` for batch 3), confirming weighted RHS sum $= \frac{217}{9} + \frac{c}{2}$ and $25 - 10a + c/2 \le \frac{217}{9} + \frac{c}{2} \implies a \ge \frac{4}{45} \implies r \ge 15 a \ge \frac{4}{3}$.

## Verdict
- **CLEAN PASS.** The `11/3` shelf-charging inequality, exact rational bracket `< 3.182275`, and every row multiplicity, width constraint, and dual-certificate calculation in the `4/3` lower bound verify cleanly in zero-float `Fraction` Python (`-W error`, `OVERALL: ALL PASS`) and zero-dependency Lean 4.36.0 (`20/20`, `-DwarningAsError=true`, `0 sorry`, `0 Classical.choice`).
