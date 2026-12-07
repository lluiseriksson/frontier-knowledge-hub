# Sweep #16223 — Turan Numbers for Berge Linear Triangles (`arXiv:2612.07461`, Cycle #1331)

- **Date:** 2026-12-07
- **Paper:** *Turan numbers for Berge linear triangles in hypergraphs*, `arXiv:2612.07461` (`math.CO`)
- **Contribution:** [#15176 — `contributions/2026-12-07_li_yu_berge_linear_triangles/NOTE.md`](../contributions/2026-12-07_li_yu_berge_linear_triangles/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-07-16253` | **Lemma ID:** `LEM-2026-12-07-333316690`
- **Verification:** **CLEAN PASS** — 33/33 exact Berge-C_3^{+r} search, extremal blowup, and Frankl-Furedi checks pass (SHA-256 `8358320a560f06095ba6fa74b45520349f47020189acba855787ccad6ef64180`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
- Verified alpha(r, k) exponents from thm:main including the strict anomaly alpha(3, 6) = 3.
- Verified 4-uniform pair-blowup bipartite hypergraphs are B(C_3)-free with n^2/16 edges and Gyori weight sum n^2/8 (thm:G, cor:G).
- Verified 3-uniform pair-singleton extremal constructions (n^2/8 edges), star B(C_3^+)-freeness (thm:FF), and C_3^{+1}/C_3^{+2} witnesses.
