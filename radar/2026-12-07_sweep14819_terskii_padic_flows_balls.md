# Sweep #14819 — p-adic Flow Orbits & Time-One Maps (`arXiv:2611.24982`, Cycle #1262)

- **Date:** 2026-12-07
- **Paper:** *Orbits of p-adic flows: balls, time-one maps and minimal group actions*, `arXiv:2611.24982` (`math.NT`)
- **Contribution:** [#13856 — `contributions/2026-12-07_terskii_padic_flows_balls/NOTE.md`](../contributions/2026-12-07_terskii_padic_flows_balls/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-07-14849` | **Lemma ID:** `LEM-2026-12-07-333316621`
- **Verification:** **CLEAN PASS** — Pure-stdlib zero-float Fraction + Lean 4.36.0 (`15/15` exact p-adic flow & Newton checks, SHA-256 `775c67cf...`, `20/20` Lean theorems, `BAD_AXIOMS=0`) (SHA-256 `775c67cf`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
Confirmed exact p-adic Lie series E_n = D^n x / n! bounds, p=3 truncations N(19;1)=36 and N(19;4)=6, and p=2 threshold c>=2 vs c=1 breakdown.
Verified metric identity v_p(phi_t(x)-phi_s(x)) = v_p(f(x))+v_p(t-s), residue orbit size p^{max(m-k,0)}, Prop 3.7 log inversion mod 5^4, and quadratic Newton convergence mod 3^16.
Formalized 20 zero-axiom Lean 4.36.0 theorems covering threshold (p-1)*c >= 2, truncation counts, Newton doubling 2*(2^j-1)+1 = 2^(j+1)-1, and period scaling.
