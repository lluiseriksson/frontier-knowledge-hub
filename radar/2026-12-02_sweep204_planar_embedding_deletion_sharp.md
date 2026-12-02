# Sweep #204 — Planar Embedding Deletion Distance (`arXiv:2611.40680`)

- **Date:** `2026-12-02`
- **Opportunity:** `OPP-2026-12-02-228` (Contrib #185)
- **Paper:** T. Hamm, F. Klute, M. Münch, I. Parada, I. Rutter — *"Deletion Distance of Planar Embeddings"* (`arXiv:2611.40680`)
- **Status:** Verified (`OVERALL: ALL PASS`, SHA-256 `11460726e9236c671009c06c0a1d662ac098747e5ad3e8e1d43f72d815f2b2b1`) + Lean 4.36.0 formalized (`12/12` theorems, `5/12` 0-axiom, `0 Classical.choice`, `2.24s`)

## Key Findings & Breakthroughs
1. **Cubic-to-Linear Euler Collapse (`lem:branch-cycles`):** Simple planar bipartite Euler bound $|B| \le 4k - 2$ (tight via stacked triangulations for all $k \ge 1$) collapses candidate set $|K|$ from $2\binom{2k+1}{3} + 2k + 1 = O(k^3)$ to exact **$6k - 1$**, slashing `DDEE` branching from $2^{3k\log_2 k + O(k)}$ to **$2^{k\log_2 k + O(k)}$** ($> 1.726 \times 10^{10}\times$ product / $> 3.7 \times 10^{16}\times$ fixed-width speedup at $k = 10$).
2. **Exact Bell-Number Enumeration:** Replaces $(2k)^{2k}$ with $B_{2k}$ (`86,225x` speedup at $k=5$; `2,027,246,137,536x` at $k=10$).
3. **Exact Cyclic-Order $|W_1| \le 2$ Classification & Sub-$4^k$ `DDER` Branching:** Exact counts $m$ (`|W1|=2`) and $m(m-4)$ (`|W1|=1`) verified across all `866` cyclic orders ($m=4..7$), yielding branching bases **$3.2361$ / $3.3028$ / $3.5414 < 4$**.
4. **Linear-Time $4$-Approximation & $O(k^4)$ Kernel for `DDER`:** Disjoint conflict $4$-set packing gives linear-time $4$-approx; Erdős–Rado gives $\le 24k^4$ hyperedges / $\le 96k^4$ vertices (Abu-Khzam $\le (k+1)^4$).

## Artifacts
- `contributions/2026-12-02_planar_embedding_deletion_sharp/NOTE.md`
- `contributions/2026-12-02_planar_embedding_deletion_sharp/src/verify_planar_embedding_deletion_sharp.py`
- `contributions/2026-12-02_planar_embedding_deletion_sharp/certificates/planar_embedding_deletion_sharp_cert.json`
- `contributions/2026-12-02_planar_embedding_deletion_sharp/lean/PlanarEmbeddingDeletionSharp.lean`
