# Log Syntomic Cohomology of Truncated Polynomials and Coordinate Axes (Park–Østvær, `arXiv:2512.02886`)

- **Cycle:** `976`
- **Date:** `2026-12-06`
- **Paper:** *Log syntomic cohomology of truncated polynomials and coordinate axes* (`main.tex`)
- **Authors:** Doosung Park, Paul Arne Østvær
- **ArXiv:** `2512.02886` (`math.AG`, `math.KT`)
- **Primary Lemma:** `park_ostvaer_log_syntomic_cohomology`
- **Verification:** `OVH Python (verify_park_ostvaer_log_syntomic_cohomology.py, -W error) + Lean 4.36.0 (ParkOstvaerLogSyntomicCohomology.lean, 20 theorems, -DwarningAsError=true, 0 omega, 0 bad axioms)`

## Key Theorems
1. **Free-Log Saturated Descent & Log Cartier Smoothness:**
   Introduces *log Cartier smoothness* (for $(A, M)$, $L_{(A,M)/\mathbb{F}_p}$ has $p$-complete Tor-amplitude in degree $0$ and the logarithmic inverse Cartier map $C^{-1} \colon \Omega^i_{(A,M)/\mathbb{F}_p} \xrightarrow{\sim} H^i(\Omega^\bullet_{(A,M)/\mathbb{F}_p})$ is an isomorphism for all $i$). Proves saturated descent for Nygaard-completed log prismatic ($\widehat{\Delta}$) and log syntomic cohomology $\mathbb{Z}_p^{\mathrm{syn}}(i)(A,M) := \mathrm{fib}(\mathrm{Fil}^{\ge i}_{\mathrm{N}} \widehat{\Delta}_{(A,M)} \xrightarrow{\varphi_p - \mathrm{can}} \widehat{\Delta}_{(A,M)})$ whenever $M$ is a free monoid.
2. **Logarithmic Motivic Representability in $\mathrm{logSH}(\mathrm{pt}_\mathbb{N})$:**
   Proves that $\mathbb{Z}_p^{\mathrm{syn}}(i)$, $\widehat{\Delta}$, $\mathrm{logTHH}$, $\mathrm{logTC}^-$, $\mathrm{logTP}$, and $\mathrm{logTC}$ are $\square$-invariant and representable in $\mathrm{logSH}_{\mathrm{k\acute{e}t}}^{\mathrm{eff}}(\mathrm{pt}_\mathbb{N})$.
3. **Explicit Computations for Projective Coordinate Axes & Truncated Polynomials:**
   - For projective log coordinate axes $D \subset \mathbb{P}^2$: $\mathbb{Z}_p^{\mathrm{syn}}(i)(D) \simeq \mathbb{Z}_p^{\mathrm{syn}}(i)(k, \mathbb{N}) \oplus \mathbb{Z}_p^{\mathrm{syn}}(i-1)(k, \mathbb{N})[-2]$.
   - For truncated polynomial log ring $(k[x]/x^e, \mathbb{N})$ over perfect $\mathbb{F}_p$-algebra $k$: $\mathbb{Z}_p^{\mathrm{syn}}(0) \simeq W(k) \oplus W(k)[-1]$ and $\mathbb{Z}_p^{\mathrm{syn}}(1) \simeq W_{ei-1}(k)[-1] \oplus W(k)[-1] \oplus W(k)[-2]$, determining $\mathrm{logTC}$ homotopy directly.
