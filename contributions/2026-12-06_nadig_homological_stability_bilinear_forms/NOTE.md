# Homological Stability for Automorphisms of Symmetric Bilinear Forms (Nadig, `arXiv:2512.13469`)

- **Cycle:** `957`
- **Date:** `2026-12-06`
- **Paper:** *Homological stability for automorphisms of symmetric bilinear forms* (`main.tex`)
- **Author:** Vikram Nadig
- **ArXiv:** `2512.13469` (`math.AT`, `math.GR`, `math.KT`)
- **Primary Lemma:** `nadig_homological_stability_bilinear_forms`
- **Verification:** `OVH Python (verify_nadig_homological_stability_bilinear_forms.py, -W error) + Lean 4.36.0 (NadigHomologicalStabilityBilinearForms.lean, 20 theorems, -DwarningAsError=true, 0 omega, 0 bad axioms)`

## Key Theorems
1. **Parity & Cofinality Criterion (`Assumption onlyassint`, `Theorem cofincritintro`):**
   Over a PID $R$ where every $r \in R$ has $r^2 \equiv 0$ or $u^2 \pmod 2$ ($u \in R^\times$; including all fields, $\mathbb{Z}$, $\mathbb{Z}[i]$, $\mathbb{Z}[\omega]$, and class-1 quadratic integer rings with $D \equiv 2, 3 \pmod 4$, excluding $D \equiv 1 \pmod 8$), $\mathrm{Unimod}^s(R)^\simeq$ admits a cofinal form iff it admits a cofinal metabolic form iff there exists $M$ with parity $P(M) = R/(2)$ iff $[R/(2) : U(R)] < \infty$. Over $\mathbb{Z}[i]$, $\mathrm{diag}(1,1,i,i)$ is cofinal metabolic and $\mathrm{diag}(1,i)$ is non-metabolic cofinal, whereas $\mathrm{diag}(1,-1)$ fails to hit $i$ mod $2$.
2. **Slope-$1/4$ Homological Stability (`Theorem mainlintro`, `Corollary sameisointro`):**
   For metabolic forms $M, F$ with $\mathrm{rank}(F) = 2$, stabilization $- \oplus F \colon H_i(O(M \oplus F)) \to H_i(O(M \oplus F^2))$ is an isomorphism for $i \le f(\mathrm{rank}(M))$ (linear of slope $1/4$), and any two metabolic planes $F, F'$ induce identical isomorphisms in the common stable range.
3. **Stable Low-Degree Cohomology of $O(\mathrm{diag}(1,-1)^n)$ (`Corollary calculationdintro`):**
   For any odd regular prime $p$, the stable $\mathbb{F}_2$ and $\mathbb{F}_p$ polynomial/exterior generators map isomorphically onto $H^*(O(\mathrm{diag}(1,-1)^n), \mathbb{F}_p)$ in degree $\le \frac{n-9}{2}$.
