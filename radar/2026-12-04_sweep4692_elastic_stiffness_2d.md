# Sweep #4692 — 2D Stiffness Tensors: Uniqueness, Stability & 4 Symbolic Audit Findings (`arXiv:2612.06146`, Cycle #318)

- **Date:** 2026-12-04
- **Authors & Paper:** Antonio Cocan, Maarten V. de Hoop, Joonas Ilmavirta, Matti Lassas & Anthony Várilly-Alvarado, *Characterization of uniqueness, stability, and reducibility for stiffness tensors in 2D*, `arXiv:2612.06146` (`math.AG` / `math.AP`)
- **Contribution:** [#4590 — `contributions/2026-12-04_elastic_stiffness_2d/NOTE.md`](../contributions/2026-12-04_elastic_stiffness_2d/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-04-4715` | **Lemma ID:** `LEM-2026-12-04-333315678`
- **Verification:** Verified with **4 symbolic findings/repairs** — pure-stdlib zero-float $\mathbb{Q}[\ba]$ exact Jacobian-minor & RREF cofactor verifier `OVERALL: ALL PASS` (`117 ms`, SHA-256 `357eb056403d1586f0240f5a0f4f889664933168a31967b1b912b11a18fac4a7`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Repairs Verified
1. **Finding F1 (`eq:conditions_to_be_slowness_polynomial`):** Labels $(c_4,c_5,c_6,c_7)$ are permuted relative to `eq:slPol`'s $(xy^3, y^4, x^2, xy)$ ordering.
2. **Finding F2 (`Line 474` False Ideal Equality, `T13`):** Explicit counterexample $\ba=(1,-1,0,1,0,2) \in \V(h_1,h_2,h_3)$ satisfies $p_1=p_2=p_3=0$ whereas $g_1=g_3=-1\ne 0$, refuting $\langle g_1,g_2,g_3\rangle = \langle p_1,p_2,p_3\rangle$ globally (equality of loci holds only after intersecting with $E^+(2)$).
3. **Finding F3 (`Lines 509–512` Degree-6 Minor Obstruction & Repair, `T14`–`T16`):** Every $6\times 6$ minor of $J(\ba)$ has degree $\le 5$ (refuting $m_1 = p_1\det\ba$ of degree $6$); exact $\Z[\ba]$ expansion repairs them to $M_{(0..4,5)} = 8\,g_1\det\ba$, $M_{(0..4,6)} = 16\,g_2\det\ba = 16\,p_3\det\ba$, and $M_{(0..4,7)} = 8\,g_3\det\ba$ ($p_2 = g_1 - g_3$, $p_1 \in \langle g_1,g_2,g_3\rangle$ via linear cofactors).
4. **Finding F4 (`Section 1.2` Concrete Example, `T3`–`T4`, `T18`–`T20`):** Stated $\ba=(2,1,1,4,1,2)$ yields $\rect(\ba)=8, \det(\ba)=10$, and $[3,2,5,6,7,-4,-4,-6]$ (not $\rect=3$ and $[5,4,7,4,7,-5,-4,-6]$), while $\SO(2)(\mathbb{Q})$ polar invariance $\rect=-4\Im(\bar z_2^2 z_4)$ and Appendix A anomalous companions check out cleanly.
