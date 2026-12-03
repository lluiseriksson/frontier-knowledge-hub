# Sweep #1525 — Hilbert Series of Jet Schemes of Determinantal Varieties (`arXiv:2611.40141`)

- **Date (UTC):** 2026-12-03T20:26:49Z
- **Contribution:** `#1479` (`contributions/2026-12-03_jet_schemes_determinantal_hilbert/`)
- **Opportunity / Lemma IDs:** `OPP-2026-12-03-1548` / `LEM-2026-12-03-333315595`
- **Paper:** Yongxin Xu & Huaiqing Zuo, *Hilbert series of jet schemes of determinantal varieties* (`arXiv:2611.40141`, `math.AG`).
- **Verification:** Pure-stdlib zero-float exact Python (`157 ms`, `OVERALL: ALL PASS`, SHA-256 `d2a4081a597627625ab236a3102e98f21c758f845bc184336320f484f6301ec8`) + **20/20** constructive Lean 4.36.0 theorems (`-DwarningAsError=true`, `1.72 s`, `0 sorry`, `0 warnings`, `0 Classical.choice`, `5` axiom-free `[]`).
- **Key Contributions:**
  1. **NEW exact closed-form symmetric-function inverse for `Lemma 3.13` (`T1`–`T5`):** Proved $\eta(t^{k+m}) = h_m(\lambda)\varepsilon^m$ and $(M_\eta^{-1})_{a,l} = (-1)^{k-a-l} e_{k-a-l}(\lambda)\varepsilon^{k-a-l}$ over $\mathbb{Z}[\varepsilon,\lambda]$, giving an explicit inversion formula for $c_{ij}^{(a)}(\varepsilon)$.
  2. **Direct symbolic $\mathbb{Q}$-rank verification of the Main Theorem (`T14`–`T19`):** Confirmed $H_{P_k(\mathcal{L}_r^{m,n})}(z) = H_{\mathcal{L}_r^{m,n}}(z)^{k+1}$ directly from coordinate rings on $P_1(\mathcal{L}_2^{2,2})$ (`[1,8,34,104]`), $P_2(\mathcal{L}_2^{2,2})$ (`[1,12,75]`), and $P_1(\mathcal{L}_2^{2,3})$ (`[1,12,72]`), plus Conca–Herzog `Thms. 1.1–1.3`.
  3. **Three manuscript errata catalogued:** Springer nilpotent Jordan partition missing transpose (`Sec. 2.3`, `line 342` vs `line 553`, verified in `T11`); "square" -> "power" (`line 211`); $Z_0 \simeq T^*F$ is Springer resolution of $\mathcal{N}$, not $\mathcal{N}$ (`line 573`).
