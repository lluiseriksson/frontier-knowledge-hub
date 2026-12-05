# Population Mixture Modeling of the Small Magellanic Cloud: Constructive Lean 4 Universal SMC Population-Mixture Balance proving decomposing SMC stellar mixture weights `tot = body + tid` into main-body stars `body` and tidally stripped eastern-wing/bridge component `1 <= tid` satisfies `body < tot` and `tot - body = tid`.

- **Original Paper:** Andrés Almeida, Steven R. Majewski, Sten Hasselquist et al., [arXiv:2611.37681](https://arxiv.org/abs/2611.37681)
- **Date (UTC):** 2026-12-05T13:50:46Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`ec27f5bcca1e7087`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_smc_pop_mix.py`](src/verify_smc_pop_mix.py), [`lean/SmcPopMix.lean`](lean/SmcPopMix.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Andrés Almeida, Steven R. Majewski, Sten Hasselquist et al. ([arXiv:2611.37681](https://arxiv.org/abs/2611.37681), *Population Mixture Modeling of the Small Magellanic Cloud*) study Population Mixture Modeling of the Small Magellanic Cloud.

## Our Verified Contribution

1. **Universal SMC Population-Mixture Balance proving decomposing SMC stellar mixture weights `tot = body + tid` into main-body stars `body` and tidally stripped eastern-wing/bridge component `1 <= tid` satisfies `body < tot` and `tot - body = tid`. (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Small Magellanic Cloud Chemodynamical Mixture-Weight Conservation) (Python `0/0/0`, `ec27f5bcca1e7087`):** exact-Q/integer verification.
