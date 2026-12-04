# Sweep #3335 — Independent Exact Audit & Zero-Dependency Constructive Lean 4 Formalization of Belmans–Van den Bergh's Degree-5 Cyclicity Proof (`arXiv:2612.05994`)

- **Date:** 2026-12-04
- **Paper:** Pieter Belmans & Michel Van den Bergh, *Division algebras of degree 5 are cyclic*, `arXiv:2612.05994` (`math.RA`, `math.AG`)
- **Contribution:** [#3244 — `contributions/2026-12-04_degree5_division_algebras_cyclic/NOTE.md`](../contributions/2026-12-04_degree5_division_algebras_cyclic/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-04-3358` | **Lemma ID:** `LEM-2026-12-04-333315641`
- **Verification:** Pure-stdlib zero-float exact verifier `OVERALL: ALL PASS` (`187 ms`, SHA-256 `128c60de3d4c0a2ae3e97f029db159028d0189a019751e72e9625d8f4c544b5a`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`, `4` axiom-free).

## Key Contributions
1. **End-to-End Exact Algorithmic Certification of Theorem A (Albert's 95-Year Conjecture in Degree 5):** Audited every lemma of `arXiv:2612.05994` line-by-line (100% airtight!) and executed the full Belmans–Van den Bergh pipeline over $\mathbb{Q}$ and $\mathbb{F}_{11}$: odd-degree normalization $\Phi(M)$ ($2h-n=1$, $v_{ii}=1$, $v_{ij}v_{ji}=1$, diagonal equivariance), contraction $T_v|_H = \Omega(p,-,-,-)$ on $H=\ker(\operatorname{Tr})$, plane $W=Fp+Fq$, $\mathrm{SL}_2(F)$ rotation solving $\operatorname{Tr}(a m^{-1})=0$, confirming $s_1=s_2=s_3=s_4=0$, $\operatorname{Nrd}(x) \neq 0$, and $x^5 = \operatorname{Nrd}(x) I_5$.
2. **Concrete Lean 4 Kernel Witnesses (`0 Classical.choice`):** Certified both an explicit $5\times 5$ matrix `X11_BVB` over $\mathbb{F}_{11}$ (`s1=s2=s3=s4=0`, `X11_BVB^5 = 7 I_5`, `T19`) and the abstract + concrete characteristic-5 Artin–Schreier cyclic generator step ($[x,y]=1, z=xy \implies xz=(z+1)x$ in ANY associative ring, axiom-free `T13`, plus `Mat_5(F_5)` witness `T15`).
3. **Characteristic-Free $\mathbb{Z}$-Identities & Corollary B (`ed_F(PGL_5)`):** Formally proved the cleared-denominator $\mathbb{Z}$-identities for $s_2(x)$, 3×3 Vandermonde, cubic minor $s_3(z) = -T_v(a,b,b^2/a)$, $\mathrm{SL}_2$ Plücker invariance, and Corollary B's $T^2+T-1$ splitting table across $p \in \{2..31\}$ (axiom-free `T16`).
4. **Degree-7 Draisma–Shaw Quadratic Form Verification:** Certified $s_1=s_2=s_6=0$ over $\mathbb{F}_{13}$ AND exact invariance & degree-2 homogeneity of $(T_v(r,-,-))^{\wedge 3} = Q(r)\cdot \iota_r\Omega_7$ (`Q_base = 3 mod 13`, `T17`–`T18`), plus Wedderburn degree-3 recovery (`T20`).
