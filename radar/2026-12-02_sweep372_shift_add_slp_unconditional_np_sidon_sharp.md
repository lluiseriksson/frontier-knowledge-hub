# Radar Sweep #372 — `arXiv:2612.02080` (Fiege, Cantaloube, Lange & Solnon)

- **Paper:** Nicolai Fiege, Théo Cantaloube, Martin Lange & Christine Solnon, *Reopening Pandora's Box: Complexity Results of Shift-Addition/Subtraction Sequences*, `arXiv:2612.02080`.
- **Contribution:** [NOTE.md](../contributions/2026-12-02_shift_add_slp_unconditional_np_sidon_sharp/NOTE.md) (Contrib #354, `OPP-2026-12-02-400`).
- **Key Results:**
  1. **Resolution of Open Problem #3 (Eliminating Assumption (A) for Depth-2 PCMM/PMCM/MCM-FT):** Local pairwise coupling dichotomy (B_w = w+3) + floating-component shift compression proves every depth-2 PCMM/PMCM/MCM-FT solution compresses (preserving exact topology, stages, length K, and targets) to shifts <= K(w+3)+2 and word length W <= (K+1)(w+3)+3 = O(Kw) -> unconditional NP-completeness (6,562 cases, 0 violations; 10^50-shift demo).
  2. **Resolution of Open Problem #2 for PCMM (Unconstrained-Depth PCMM Is Unconditionally NP-Complete):** Stage-rank propagation forces |sigma_j(P)| >= rank_Q(C) = |E| at every stage j, so any depth k >= 3 requires #P >= 3|E| > 2|E| + kappa = K whenever kappa < |E| (guaranteed universally via K_4 gadget padding), forcing k = 2.
  3. **Quadratic Reduction of Extended Sidon Bound (lem:poly_size_ext_sidon: O(n^4) -> O(n^2)):** Closed-form S_p = {6*(2pk + (k^2 mod p)) + 3 : 0 <= k < p} <= 12*p^2 satisfies (S1)-(S4) + odd + >=3 for all odd primes p (459x smaller at p=53: 33,081 vs 15,191,179).
  4. **Sharp Additive Pipelined Upper Bound (lem:solution):** Exact balanced-tree bound A(w) <= w + ceil(log2 w) - 2 (tight at every w = 2^m + 1) cuts K* from multiplicative (ceil(log2 wt_max)+1)*sum(wt) to additive sum(wt) + |C|*ceil(log2 wt_max).
- **Verification:** Pure-stdlib zero-float Python (`OVERALL: ALL PASS`, SHA-256 `be07c4874a52c636`) + Lean 4.36.0 `20/20` (`-DwarningAsError=true`, `0 sorry`, `0 Classical.choice`).
