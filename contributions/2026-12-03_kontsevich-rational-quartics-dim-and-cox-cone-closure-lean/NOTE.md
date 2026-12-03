# Cox Rings of Kontsevich Spaces of Rational Quartics: Constructive Lean 4 Dimension Formula dim M_{0,0}(P^r, 4) = 5r + 1 & Finitely-Generated Monoid Cone Closure

- **Original Paper:** Alex Massarenti, [arXiv:2612.02266](https://arxiv.org/abs/2612.02266)
- **Date (UTC):** 2026-12-03T02:44:32Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`77bf3bebff1ee37a`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_kontsevich_cox_cone.py`](src/verify_kontsevich_cox_cone.py), [`lean/KontsevichCoxCone.lean`](lean/KontsevichCoxCone.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Alex Massarenti ([arXiv:2612.02266](https://arxiv.org/abs/2612.02266), *Finite generation of Cox rings of Kontsevich spaces of rational quartics*) proves that `M̄_{0,0}(ℙ^r, 4)` is of Fano type — hence a Mori dream space with finitely generated Cox ring — for every `r >= 1`.

## Our Verified Contribution

1. **Kontsevich Quartic Dimension `5r + 1`, Anticanonical Step & Finitely-Generated Monoid Cone Closure (Lean 4 `2/2`, `0 Classical.choice`):** Proves constructively: (a) for all `r >= 1, d >= 1`, `dim M̄_{0,0}(ℙ^r, 4) = 5r + 1`, `dim M̄_{0,0}(ℙ^r, d+1) = dim M̄_{0,0}(ℙ^r, d) + (r + 1)`, and `0 <= dim M̄_{0,0}(ℙ^r, d)`; and (b) over ANY commutative monoid `CMonoid M` and ANY finite generator list `G : List M`, the finitely-generated Cox/effective cone `InCone S G` contains `0` and is strictly closed under addition and arbitrary `ℕ`-scaling (`[propext]` only, `0 Classical.choice`)!
2. **476-Check Kontsevich Dimension & Effective-Cone Audit (Python `0/0/0`):** Audits 200 `(r, d)` dimension-step checks (`dim = 0 <-> (r, d) = (1, 1)`), 20 rational-quartic `5r + 1` checks, and 256 finitely-generated `ℤ^3` monoid-cone closure checks.
