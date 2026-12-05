# Graphical Stability Conditions & Routh-Hurwitz Gap (`arXiv:2611.36120`)

- **Paper:** Diogo Poças, Guilherme Ramos, Sérgio Pequito, *Graphical stability conditions for sparse matrix spaces: a two-sided gap* (`arXiv:2611.36120`).
- **Core Mechanisms:**
  1. **Strict 5-Tier Hierarchy for Structural Stability:**
     $$\text{peelable} \subsetneq \text{stable} \subsetneq \text{SCC-Routh--Hurwitz} \subsetneq \text{SCC-packable} \subsetneq \text{SCC-rooted \& packable}.$$
  2. **Routh-Hurwitz Structural Table (`def:scc-rh`):** For $\chi_A(s) = s^n + p_1 s^{n-1} + \dots + p_n$, structural positions ($i + 2j \le n$) have cardinality $\lfloor (n+2)^2/4 \rfloor = O(n^2)$ with recursion $R_{i,j} = R_{i-2,j+1} - (R_{i-2,0}/R_{i-1,0}) R_{i-1,j+1}$ andHurwitz determinant quotients $R_{k,0} = \Delta_k / \Delta_{k-1}$. Backward induction ($R_{i,j+1} = R_{i+2,j} + (R_{i,0}/R_{i+1,0}) R_{i+1,j+1}$) proves every stable SCC has strictly positive table entries at all structural positions.
  3. **Exact Order-3, Order-4, and Order-5 Separating Witnesses:**
     - **Order 3 (`prop:notnec`):** $A = [[-1,1,0],[0,0,1],[1/2,-1,0]]$ gives $\chi_A(s) = s^3 + s^2 + s + 1/2$ with positive Routh column $(1, 1, 1/2, 1/2)$ (Hurwitz stable), while disjoint size-1 (`{1}`) and size-2 (`{2,3}`) packings forbid peelability ($G_1 \subset G_2$).
     - **Order 4 SCC-vs-Global (`prop:packable-not-scc-packable`):** Packings of sizes $1,2,3,4$ exist globally, yet SCC $\{2,3,4\}$ lacks a size-2 cycle packing.
     - **Order 4 Packable-not-RH (`prop:packable-not-rh`):** Symbolic algebraic cancellation $p_3 = p_1 p_2$ forces $R_{2,0} = p_2 - p_3/p_1 \equiv 0$.
     - **Order 5 SCC-RH-not-Stable (`prop:rh-not-sufficient`):** Assignment $a_{11}=-2, a_{23}=1$, others $-1$ yields nonzero Routh-Hurwitz column $(1, 2, -1/2, 5, 3/5, 1)$, whereas any stable realization requires $p_1 = -c > 0,\ p_2 = -u > 0,\ p_5 = u v > 0 \implies R_{2,0} = -v/c < 0$.
  4. **Complexity Contrast & $n=5$ Census:** SCC-Routh-Hurwitz / packability reduce to Polynomial Identity Testing ($\mathrm{RP}$), whereas peelability is $\mathrm{NP}$-complete via SAT; over all $2^{25} = 33,554,432$ 5-vertex digraphs, $21,793,941$ are packable, $21,787,581$ stable, and $20,445,031$ peelable.
- **Artifacts:**
  - Exact rational verifier: `verify_sms_graphical_stability_gap.py`
  - Zero-axiom Lean 4 formalization: `SmsGraphicalStabilityGap.lean`
