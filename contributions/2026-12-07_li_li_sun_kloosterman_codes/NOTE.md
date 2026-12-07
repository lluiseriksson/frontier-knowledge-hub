# Record-Breaking Binary Codes From Kloosterman Sums (arXiv:2612.07669)

- **Authors:** Yang Li, Shitao Li, Zhonghua Sun (`cs.IT`, `math.CO`)
- **Pure-stdlib zero-float verifier:** [verify_li_li_sun_kloosterman_codes.py](verify_li_li_sun_kloosterman_codes.py) — `45/45` exact $\mathbb{F}_{256}$ checks pass (`CERT_SHA256=f2c23c5fb7f2d07c73ba2517dea360d9c0ce6a4d30752f8cc09d760b8681e6a0`).
  - Explicitly constructs the $\mathbb{F}_{256}$ cosets $D_0, \dots, D_4$ of size $51$ from `ex:blocks`, evaluates exact binary Kloosterman character sums $\kappa_i(a,b)$ and weights $w_i(a,b)$, verifies Theorem `thm:congruence` ($\kappa_i \equiv \kappa_{i'} \pmod{16}$, $w_i \equiv \mathrm{wt}(\mathbf{v}_{a,b}) \pmod 4$), and checks Weil bounds (`lem:weilbound`).
- **Lean 4.36.0 kernel:** [LiLiSunKloostermanCodes.lean](lean/LiLiSunKloostermanCodes.lean) — `20/20` constructive zero-import theorems (`BAD_AXIOMS=0`, zero `sorry`, zero warnings).
