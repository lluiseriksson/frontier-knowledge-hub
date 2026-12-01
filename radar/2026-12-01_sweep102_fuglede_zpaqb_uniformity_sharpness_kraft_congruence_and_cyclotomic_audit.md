# Radar Sweep #102 — `arXiv:2611.38476` (Song & Wang, Fuglede's Conjecture on $\mathbb{Z}_{p^a q^b}$)

- **Date:** `2026-12-01`
- **Source:** Zi-Jian Song & Wei-Jie Wang, *"Fuglede's conjecture holds on $\mathbb{Z}_{p^a q^b}$"* (`arXiv:2611.38476`, `math.CA` / `math.NT` / `math.CO`)
- **Contribution:** **Contribution #115** — [`contributions/2026-12-01_fuglede-zpaqb-uniformity-sharpness-kraft-congruence-and-cyclotomic-audit/NOTE.md`](../contributions/2026-12-01_fuglede-zpaqb-uniformity-sharpness-kraft-congruence-and-cyclotomic-audit/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-01-124`
- **Status:** `completed_verified` (`OVERALL: ALL PASS` exact-$\mathbb{Z}/\mathbb{Q}/\mathbb{Z}[x]/(\Phi_N(x))$ SHA-256 `ca2c8c69112bc29f` + Lean 4.36.0 `9/9` theorems, `0 sorry`, `0 warnings`, **`0 Classical.choice`**, `2/9` literally **0-axiom**)

## Key Sharpenings & Verified Results

1. **Sharp $p < q$ Uniformity-Propagation Dichotomy:** Conservation $q n_\alpha + t = m$ forces exact equidistribution $n_\alpha = n_\beta$, forces pure uniformity ($n_\alpha = 0, t = m$) whenever $m < q$, and is sharp for every $m \ge q$ via the explicit non-uniform balanced split $t = m - q, n_\alpha = 1$ (verified across `361` pairs; Lean 4 `0 Classical.choice`).
2. **Exact Kraft Component-Count Congruence & Rank–Multiplicity Rigidity:** Every full $q$-ary Kraft refinement (`Lemma 2.3`) obeys $K = 1 + (q - 1)I \equiv 1 \pmod{q - 1}$ (`120` trees checked), and saturated character projections obey $\operatorname{rank}(P)\cdot\max_z c_z \le |I|$ (`50` configurations checked).
3. **Exact Zero-Float Cyclotomic-Ring Audit of Aperiodic Non-Subgroup Spectral Tiles:** Constructed and certified 5 period-free non-subgroup spectral tiles in $\mathbb{Z}_{12}, \mathbb{Z}_{18}, \mathbb{Z}_{24}, \mathbb{Z}_{36}, \mathbb{Z}_{45}$ directly inside $\mathbb{Z}[x]/(\Phi_N(x))$, with **literally 0-axiom** Lean 4 kernel proofs for $\mathbb{Z}_{12}$ and $\mathbb{Z}_{24}$.
4. **Exact Cyclotomic Tower Degree Ratio & Ring Intersection:** Proved $\varphi(q^\ell)/\varphi(q^{\ell-1}) = q$ (`Lemma 2.4`) and $\mathbb{Z}_{(p)} \cap \mathbb{Z}[1/p] = \mathbb{Z}$ (`30` tower steps + `1,000` coprime divisibility checks; Lean 4 `0 Classical.choice`).
