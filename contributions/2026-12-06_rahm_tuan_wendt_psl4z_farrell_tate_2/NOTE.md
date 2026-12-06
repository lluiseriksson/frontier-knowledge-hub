# Mod-2 Farrell–Tate Cohomology of $\mathrm{PSL}_4(\mathbb{Z})$ and Discrete Morse Reduction (`arXiv:2507.15368`, Cycle #1080)

- **Paper:** *The 2-torsion in the Farrell--Tate cohomology of $\mathrm{PSL}_4(\mathbb{Z})$, and torsion subcomplex reduction via discrete Morse theory*, Alexander D. Rahm, Bui Anh Tuan, and Matthias Wendt (`arXiv:2507.15368`).
- **Core Results:**
  1. **Mod-2 Cohomology Dimensions (Thm. 1):** In degrees $0 \le q \le 6$, $\dim_{\mathbb{F}_2}\widehat{H}^q(\mathrm{PSL}_4(\mathbb{Z}); \mathbb{F}_2) = [1, 0, 5, 7, 7, 17, 27]$, agreeing with ordinary group cohomology $H^q(\mathrm{PSL}_4(\mathbb{Z}); \mathbb{F}_2)$ above the virtual cohomological dimension $\mathrm{vcd} = 6$.
  2. **Exact Hilbert–Poincaré Series:**
     $$\sum_{q=0}^\infty \dim_{\mathbb{F}_2}\widehat{H}^q(\mathrm{PSL}_4(\mathbb{Z}); \mathbb{F}_2)\cdot T^q = \frac{2T^{11}-T^{10}-4T^9-3T^8+3T^7+5T^6-3T^4+T^3+4T^2-T+1}{(T^2+T+1)^2(T+1)(T-1)^4}.$$
  3. **Equivariant Discrete Morse Torsion Reduction:** Simplifies Voronoi perfect-form cell complexes via equivariant acyclic matchings, achieving $E_2$-degeneration in degrees $> \mathrm{vcd} = 6$.
- **Verification:** Pure stdlib zero-float Python exact polynomial expansion verifier (`verify_rahm_tuan_wendt_psl4z_farrell_tate_2.py`) + 20-theorem constructive Lean 4.36.0 proof (`RahmTuanWendtPsl4zFarrellTate2.lean`, `0 Classical.choice`, `0 sorry`).
