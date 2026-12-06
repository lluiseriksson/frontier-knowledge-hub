# Chromatic Heights of Homotopy Fixed Points of Iterated THH of Connective Spectra (Zha, `arXiv:2611.23819`)

- **Cycle:** `967`
- **Date:** `2026-12-06`
- **Paper:** *Chromatic heights of homotopy fixed points of iterated topological Hochschild homology of connective spectra* (`height_connective.tex`)
- **Author:** Jiaxi Zha
- **ArXiv:** `2611.23819` (`math.AT`)
- **Primary Lemma:** `zha_chromatic_heights_iterated_thh`
- **Verification:** `OVH Python (verify_zha_chromatic_heights_iterated_thh.py, -W error) + Lean 4.36.0 (ZhaChromaticHeightsIteratedThh.lean, 20 theorems, -DwarningAsError=true, 0 omega, 0 bad axioms)`

## Key Theorems
1. **Chromatic Redshift for Iterated $\mathrm{THH}$ Fixed Points (`Theorem thm1`):**
   If $R$ is a connective $\mathbb{E}_\infty$-ring spectrum of chromatic height $m = -1$ or $m \ge 1$ ($p$-local when $m = -1$), then for every $n \ge 1$, the $T^n$-homotopy fixed points of $n$-fold iterated topological Hochschild homology satisfy
   $$\mathrm{height}\bigl((T^n \otimes R)^{hT^n}\bigr) = m + n,$$
   matching the height of $n$-fold iterated algebraic $K$-theory $K^{(n)}(R)$.
2. **Height-Zero Trichotomy (`Theorem thm2`):**
   For a $p$-local connective $\mathbb{E}_\infty$-ring $R$ of height $0$ and $n \ge 1$, $\mathrm{height}((T^n \otimes R)^{hT^n})$ equals:
   - $0$ if $p \in \pi_0(R)^\times$;
   - $n - 1$ if $p \notin \pi_0(R)^\times$ and $(\pi_0(R))^\wedge_p[1/p] = 0$;
   - $n$ if $(\pi_0(R))^\wedge_p[1/p] \ne 0$.
3. **Full Chromatic Support of Iterated $\mathrm{THH}$ of $\mathrm{BP}\langle n \rangle$ (`Theorem thm3`):**
   For any $\mathbb{E}_3$-$\mathrm{MU}$-algebra structure on $\mathrm{BP}\langle n \rangle$ ($n \ge 1$) and $m \in \{2, 3\}$, $\mathrm{supp}\bigl((\int_{T^m}\mathrm{BP}\langle n \rangle)^{hT^m}\bigr) = \{0, 1, \dots, m + n\}$ (and likewise for $K^{(m)}(\mathrm{BP}\langle n \rangle)$ via purity).
