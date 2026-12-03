# Sweep #1522 — Weakened Gallai–Ramsey Number $\mathrm{gr}_3^2(K_7)=17$ & Full Exact Table (`arXiv:2611.40188`)

- **Date:** 2026-12-03 | **Node:** `msi-knowledge-scout` | **Contrib:** `#1476` | **OPP:** `OPP-2026-12-03-1545` | **LEM:** `LEM-2026-12-03-333315592` | **Milestone:** `3,600 / 3,600` Verified Lean 4.36.0 Theorems!
- **Paper:** Mudit Aggarwal, Andrew Alexander, Kyle Bierly, & Jeffrey Dawson, *The weakened Gallai--Ramsey number $\mathrm{gr}_3^2(K_7)=17$* (`arXiv:2611.40188`, `math.CO`)
- **Contribution Dir:** `contributions/2026-12-03_weakened_gallai_ramsey_k7/`
- **Verification:** Pure-stdlib zero-float exact verifier (`OVERALL: ALL PASS`, `10,551 ms`, SHA-256 `5602ee405fa87a66b6647e5d95a3bcfe75eab4b191486c209511013f0e42d7fb`) + **20/20** zero-dep Lean 4.36.0 theorems (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`, `11` axiom-free `[]`).

## Highlights
1. **Direct Constructive Audit of ALL Paper Lower-Bound Witnesses (`T1`–`T10`):** Verified `E_4..E_8`, `Fig. 3` ($K_7$), `Fig. 5` ($K_8$), `Fig. 7` ($K_{10}$), `Fig. 8` ($K_{12}$), and **`Fig. 9` ($K_{16} = C_5[D_4, K_3^B, K_3^B, K_3^B, K_3^B]$)** — all 560 triangles rainbow-free and no two-colored $K_7$ proved **axiom-free `[]`** in Lean 4.36.0!
2. **Complete Exact Gallai-Partition DP over ALL `1 + 8 + 68 = 77` Biconnected Base Graphs (`r = 4, 5, 6`):** Independently proved ALL 35 exact values $g(a,b,c)$ for $3 \le a \le b \le c \le 7$ (confirming `gr(K_7)=17`, `g(4,6,6)=9`, `g(5,5,7)=11`, `g(6,6,7)=13`) AND determined **9 exact off-diagonal values**: $g(3,5,7)=8$, $g(3,7,7)=9$, $g(4,5,7)=9$, $g(4,6,7)=10$, $g(4,7,7)=10$, $g(5,6,6)=11$, $g(5,6,7)=12$, $g(5,7,7)=13$, and **$g(6,7,7)=16$** (constructively witnessed axiom-free in `T11` by $K_{15} = K_3^G[C_5^{\mathrm{BR}}, C_5^{\mathrm{BR}}, C_5^{\mathrm{BR}}]$)!
3. **Structural & Upper-Bound Closures (`T12`–`T20`):** Formalized Gallai blow-up preservation, `Lemma 1`, `Lemma 5`, `Thms. 10–13` arithmetic closures, and `r ≠ 3` (plus audited the Fig. 9 TikZ side/diagonal layout).
