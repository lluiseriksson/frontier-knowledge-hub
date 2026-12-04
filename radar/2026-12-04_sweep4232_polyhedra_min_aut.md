# Sweep #4232 — $M(2)_n$ Construction Inversion, False Lemma 2.6, Planar $Q_3$ Counterexample & Constructive Lean 4 Audit of Maffucci's Minimal-Vertex Polyhedra (`arXiv:2612.05817`)

- **Date:** 2026-12-04
- **Paper:** Riccardo W. Maffucci (Univ. of Turin), *The polyhedra with given automorphism group and minimal number of vertices*, `arXiv:2612.05817` (`math.CO`)
- **Contribution:** [#4133 — `contributions/2026-12-04_polyhedra_min_aut/NOTE.md`](../contributions/2026-12-04_polyhedra_min_aut/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-04-4255` | **Lemma ID:** `LEM-2026-12-04-333315658`
- **Verification:** Pure-stdlib zero-float exact verifier `OVERALL: ALL PASS` (`11084 ms`, SHA-256 `cda5a9011d161bed718a5940e65b83640928b14bbb0c10f759aa90d6d92f307c`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Contributions
1. **Finding F1 — Critical Inversion in Proposition 4.2 / Line 675 ($M(2)_n$, `T2`–`T4`, `T7`–`T10`):**
   - Base graph has `3n` edges (not `4n`).
   - Option 1 (claimed $M(2)_n$: $s=1$, $U$-cycle, $U'$ empty) has $\deg(u'_i) = 2$ (**NOT $3$-connected, NOT a polyhedron!**) AND admits reflection $\psi$ giving $\mathrm{Aut} = \mathbb{D}_n$ (order `2n`), not $\mathbb{Z}_n$.
   - Option 3 (discarded on line 675 as "gyroelongated $n$-bipyramid"!) has $s=2$ + $U$-cycle (`|V|=2n+2, |E|=5n, |F|=3n`), is $3$-connected, admits an exact orientable genus-$0$ spherical embedding (`2n` triangles + `n` quads, certified for $n=4, 8, 12$), and has $\mathrm{Aut} = \mathbb{Z}_n$ — it IS the true $M(2)_n$! (Gyroelongated $n$-bipyramid requires BOTH $U$-cycle and $U'$-cycle, `|E|=6n`.)
2. **Findings F2, F3 & F4 — Refutations of Lemma 2.6, $b \neq -a$ Exclusion & $6K_1$ Typo (`T5`, `T11`–`T13`):**
   - **F2 (Line 364):** Lemma 2.6 omits "in $\langle U \rangle$", refuted by $W_4$ (`|Aut|=8 > 1`) and $B_5$ (`|Aut|=20 > 2`).
   - **F3 (Lines 596, 656, 662):** $b \equiv -a \pmod n$ IS realized by planar $3$-regular bipartite $Q_3$ ($n=4, a=1, b=3$), whose contraction is $2$-regular $C_4$ (not $4$-regular), and $c=0$ immediately yields the reflection $\psi \in \mathrm{Aut}(Q_3)$.
   - **F4 (Lines 857 & 859):** `6K_1` (`6` verts, `0` edges) must be `6K_2` (`12` verts, `6` edges $\implies E=30, F=14$).
3. **Finding F5 — Complete Appendix B & Section 5 Audit (`T1`, `T6`, `T14`–`T20`):** Exhaustively certifies all Hamiltonian outerplanar graphs on $p=4,5,6$ (`3, 11, 45`), Table 2 ($H_1, H_2, H_2'$, diamond), $L_n$ & $M(1)_n$ ($n=3..6$), and $2\mathfrak{A}_4$ Diophantine uniqueness.
