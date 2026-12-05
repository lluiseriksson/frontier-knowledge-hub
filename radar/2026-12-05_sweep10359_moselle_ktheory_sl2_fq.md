# Sweep #10359 — Higher Algebraic K-Theory and p-Torsion Hilbert Series of k[SL_2(F_q)], k[PSL_2], k[PGL_2], k[GL_2] (`arXiv:2606.21421`, Cycle #807)

- **Date:** 2026-12-05
- **Paper:** *The algebraic K-theory of k[SL_2(F_q)]*, `arXiv:2606.21421` (`Modular Group Rings, Trace Methods & Algebraic K-Theory`)
- **Contribution:** [#9897 — `contributions/2026-12-05_moselle_ktheory_sl2_fq/NOTE.md`](../contributions/2026-12-05_moselle_ktheory_sl2_fq/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-05-10389` | **Lemma ID:** `LEM-2026-12-05-333316166`
- **Verification:** **CLEAN PASS** — OVH Python (`verify_moselle_ktheory_sl2_fq.py`, `-W error`, 236 exact Hilbert-series/Sylow-TC/Frobenius checks, sha256 `4ff40195a449bf6b966f240ebaef29026b8a2e671ab3a8802ed12e7aa2749f39`) + Lean 4.36.0 (`MoselleKTheorySl2Fq.lean`, 20 theorems, `-DwarningAsError=true`, 0 `omega`, 0 bad axioms) (SHA-256 `4ff40195a449bf6b966f240ebaef29026b8a2e671ab3a8802ed12e7aa2749f39`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
- Exact modular group-ring K-theory: determines the complete p-torsion k^{n_i} in K_i(k[G]) for all i>0 via closed rational generating functions.
- Elementary abelian Sylow & cyclic assembly: reproves LRRV cyclic assembly in Nikolaus-Scholze form and evaluates TC_i(k[C_p^r]; p) = k^{n_i} with factor (p^r - 1).
- Frobenius normalisers & Brown complex reduction: splits Frobenius Borel Borel groups F_q x| F_q^* and decomposes TC_i(k[G]; p) over stabilizers of Delta_p(G).
