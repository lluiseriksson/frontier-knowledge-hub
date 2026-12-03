# Frontier Radar — Sweep #890 (2026-12-03)

- **Target:** arXiv:2612.02532 — *Distributions of mesh patterns of short lengths on 132-avoiding permutations* (Akyedeli Galehenbek, Alice L. L. Gao, Sergey Kitaev, Ya-Xing Li, Yun Li, Amirzhan Zhanseitov, `math.CO`)
- **Contribution:** `#860` (`contributions/2026-12-03_mesh_patterns_132_123_distributions/`)
- **Opportunity ID:** `OPP-2026-12-03-913` | **Ledger Lemma ID:** `LEM-2026-12-03-14792`
- **Python Verifier:** `ALL PASS` (`1,895 ms`, zero-float 9-bit SOS-DP, SHA-256 `9bd20d668c33efab...`)
- **Lean 4.36.0 Proof:** `20/20` theorems (`1.87 s`, `0 sorry`, `0 warnings`, `0 Classical.choice`, `9` axiom-free `[]`)

## Key Findings & Further Question #3 Census on Av(123)
1. **Full n=0..7 SOS-DP Audit of Av(132):** Verified all 1,024 length-2 mesh patterns two full Catalan levels deeper than the paper (up to C_7=429): exact 384=2^7+2^8 occurrence-set classes, M_0..7=[1,1,1,23,85,91,91,91] (D_132=91), Z_0..7=[1,1,1,5,17,23,23,23] (W_132=23), exact 48 same-shading codes (Cor. 5.2), all 52 Table 1 tree-involution pairs (10,244 pointwise checks, n<=6), all 65,536 Lemma 4.7 uniform recurrence checks, and all 4 Corollary 5.4 Wilf GFs (A001, A005, A008, A011) through z^7.
2. **Exact Av(123) Forced-Empty Theorem & n=0..7 Census (Further Question #3):** Proved Av(123) forces exactly cells {(0,0),(1,1),(2,2)} empty for 12 and ZERO cells empty for 21 -> exact 2^6+2^9=576 occurrence-set classes (3:2 ratio vs Av(132)); computed M_0..7=[1,1,1,30,137,161,162,162] (D_123>=162, splitting at n=6) and Z_0..7=[1,1,1,6,31,67,71,72] (W_123>=72, still splitting at n=7, >3.13x W_132!), with <=23 same-shading codes surviving at n=7.
3. **Constructive Catalan BinTree Formalization:** Formalized all 4 nontrivial tree involutions (phi_1..phi_4), Thm. 4.1 (inc=vdec o mu), all 6 groups of Thm. 4.3, Thm. 4.6(ii) bridge closed form q_2=(rmax-1)*rmin, and auxiliary pointwise identities in 20 zero-Classical.choice Lean 4 theorems (9 completely axiom-free []).
