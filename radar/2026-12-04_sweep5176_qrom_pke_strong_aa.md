# Sweep #5176 — Strong Aaronson-Ambainis & PKE Impossibility in QROM (`arXiv:2612.06198`, Cycle #365)

- **Date:** 2026-12-04
- **Paper:** *The Strong Aaronson-Ambainis Conjecture and Impossibility of PKE in QROM*, `arXiv:2612.06198` (`quant-ph / cs.CC / cs.CR`)
- **Contribution:** [#5030 — `contributions/2026-12-04_qrom_pke_strong_aa/NOTE.md`](../contributions/2026-12-04_qrom_pke_strong_aa/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-04-5201` | **Lemma ID:** `LEM-2026-12-04-333315725`
- **Verification:** **CLEAN PASS** — Pure-stdlib zero-float exact Q(sqrt(2)) quantum query + Sim potential + parameter verifier OVERALL: ALL PASS (SHA-256 `57988daf9c9bc131c69826316cf3bd0927017801f8d0566882688f8b83794e53`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
- Exact Q(sqrt(2)) 2-query quantum circuit simulator over all 16 4-bit oracles verified sum_i QW_{A,i}(x) == q, pointwise & average hybrid influence bounds |p_A(x)-p_A(x^(i))|^2 <= 4*q*QW_{A,i}(x) (64 pairs x 2 circuits), and exact Sim variance-potential drop E_b[Phi(D u {(i,b)})] == Phi(D) - a_{A,i}(D) across all 65 non-leaf partial assignments (108 transitions).
- Verified AND_d influence gap Inf_i(AND_d) = 2^{1-d} across d=1..12, Turturean query-pattern exponent propagation (2 + 14/5 = 24/5), and lem:heavy cancellation (q^{-2}, eps^4, L^{-1}, C_1/(64*(C_1+1)) < 1/64).
- Verified thm:main simulation block/query bounds (clm:block q/(hl) <= 1/8, clm:query-count 8^{-c} <= delta/4) across 24 tuples and thm:pke QROM attack budgets (clm:small t^2+t <= 2t, clm:all-rounds 3*eps/100 <= eps/4, clm:challenge 4q^2/R <= eps^2/16, O(q^{20} eps^{-12})) across 18 tuples.
