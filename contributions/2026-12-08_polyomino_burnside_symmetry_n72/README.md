# Enumeration of Fixed, One-Sided & Free Polyominoes up to $n = 72$ (`arXiv:2612.10477`)

- **Paper:** *Counting polyominoes up to $n=72$* — Toshihiro Shirakawa, Sora Kase, Ryuhei Uehara (`math.CO`).
- **Core results verified:**
  1. **Exact Burnside–Cauchy–Frobenius orbit formulas (`Lemma 1`):**
     $$\mathrm{Free}(n) = \frac{1}{8}\bigl(\mathrm{Fixed}(n) + 2M(n) + R_{180}(n) + 2R_{90}(n)\bigr), \qquad \mathrm{OneSided}(n) = \frac{1}{4}\bigl(\mathrm{Fixed}(n) + R_{180}(n) + 2R_{90}(n)\bigr)$$
     together with exact symmetry decompositions $M(n) = M_{90}(n) + M_{90V}(n) + M_{45}(n)$, $R_{180}(n) = R_{180C}(n) + 2R_{180M}(n) + R_{180V}(n)$, and $M_{90V}(2k) = \mathrm{Fixed}(k)$, $M_{90V}(2k+1) = 0$.
  2. **Exact 40-digit cross-consistency verification at $n = 71$ and $n = 72$ (`Table 1`, `Table 2`):** Verified the Burnside reflection-elimination identity $4\mathrm{Free}(n) - 2\mathrm{OneSided}(n) = M(n)$ exactly against the full $40$-digit integers at $n = 71$ ($M_{90V}(71)=0$, $M_{90}(71) + M_{45}(71)$ matches $4\mathrm{Free}(71) - 2\mathrm{OneSided}(71)$ to every single digit!), and extracted exact integer $2R_{90}(71) = 4\mathrm{OneSided}(71) - \mathrm{Fixed}(71) - R_{180}(71) > 0$ and $2R_{90}(72) > 0$ ($8 \mid \text{num}$ and $4 \mid \text{num}$).
  3. **Direct lattice polyomino enumeration for $n = 1..5$:** Independently generated all fixed, one-sided, and free polyominoes on $\mathbb Z^2$ up to $n = 5$ ($\mathrm{Fixed} = 1,2,6,19,63$; $\mathrm{OneSided} = 1,1,2,7,18$; $\mathrm{Free} = 1,1,2,5,12$), verifying every symmetry orbit count against `Lemma 1` and checking the Klarner bound $\mathrm{Fixed}(n)/8 \le \mathrm{Free}(n) \le \mathrm{Fixed}(n)$.
- **Artifacts:**
  - Exact 40-digit Burnside cross-check & lattice polyomino enumerator: [verify_polyomino_burnside_symmetry_n72.py](./verify_polyomino_burnside_symmetry_n72.py)
  - Constructive `Init`-only Lean 4.36.0 proofs (20 theorems): [PolyominoBurnsideSymmetryN72.lean](./lean/PolyominoBurnsideSymmetryN72.lean)
