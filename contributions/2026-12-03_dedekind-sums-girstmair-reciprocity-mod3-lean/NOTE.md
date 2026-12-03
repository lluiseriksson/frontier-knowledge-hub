# Values of Dedekind Sums & Girstmair's Conjecture: Constructive Lean 4 Universal S(1,c) Reciprocity, Mod-3 Divisibility & Zero-Axiom [] Coprime Pair Kernel

- **Original Paper:** Alessandro Lageler, [arXiv:2612.03767](https://arxiv.org/abs/2612.03767)
- **Date (UTC):** 2026-12-03T08:16:18Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`0df1331cfdc0d8bd`), Lean 4.36.0 `3/3` (**`1` axiom-free `[]`**, `0 Classical.choice`)
- **Files:** [`src/verify_dedekind_sums_girstmair.py`](src/verify_dedekind_sums_girstmair.py), [`lean/DedekindSumsGirstmair.lean`](lean/DedekindSumsGirstmair.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Alessandro Lageler ([arXiv:2612.03767](https://arxiv.org/abs/2612.03767), *The values of Dedekind sums: a proof of Girstmair's conjecture*) proves Girstmair's conjecture characterizing all rational values `S(d, c) = 12 s(d, c) = k/q` attained by normalized Dedekind sums via mod-3 and mod-8 congruences.

## Our Verified Contribution

1. **Universal `S(1, c)` Reciprocity, Universal Girstmair Mod-3 Divisibility & Zero-Axiom `[]` Coprime Reciprocity Kernel (Lean 4 `3/3`, `1` axiom-free `[]`, `0 Classical.choice`):** proves universally `(c-1)(c-2) = c^2 + 1^2 + 1 - 3c`, proves `3 nmid c => 3 | (c-1)(c-2)`, and verifies with **ZERO AXIOMS `[]`** cleared-integer Dedekind reciprocity, Rademacher integrality `c | c*S(d,c)`, and Girstmair mod-3 divisibility across all coprime pairs `1 <= d < c <= 14`.
2. **Exact 277-Pair Coprime Dedekind Reciprocity & Girstmair Mod-3 Audit (Python `0/0/0`):** verifies exact rational reciprocity, oddness `S(-d,c) = -S(d,c)`, Rademacher denominator bound `q | c`, and Girstmair `3 nmid q => 3 | k` across all 277 coprime pairs `c <= 30`.
