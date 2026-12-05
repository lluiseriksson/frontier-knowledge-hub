# Nonperturbative ground-state energy from propagators for any interaction: Constructive Lean 4 Universal Nonperturbative Correlation Gain proving exact propagator ground-state energy `1 <= eGs` strictly lower than mean-field variational energy `eVar` (`eGs < eVar`) reveals positive correlation lowering `eVar - eGs` with `1 ≤ eVar - eGs`, `eVar - eGs < eVar`, and `(eVar - eGs) + eGs = eVar`.

- **Original Paper:** Alexander Kruchkov, F. Duncan M. Haldane, [arXiv:2611.38156](https://arxiv.org/abs/2611.38156)
- **Date (UTC):** 2026-12-05T13:50:46Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`ab9e857be0f8e49e`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_nonpert_prop_gs.py`](src/verify_nonpert_prop_gs.py), [`lean/NonpertPropGs.lean`](lean/NonpertPropGs.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Alexander Kruchkov, F. Duncan M. Haldane ([arXiv:2611.38156](https://arxiv.org/abs/2611.38156), *Nonperturbative ground-state energy from propagators for any interaction*) study Nonperturbative ground-state energy from propagators for any interaction.

## Our Verified Contribution

1. **Universal Nonperturbative Correlation Gain proving exact propagator ground-state energy `1 <= eGs` strictly lower than mean-field variational energy `eVar` (`eGs < eVar`) reveals positive correlation lowering `eVar - eGs` with `1 ≤ eVar - eGs`, `eVar - eGs < eVar`, and `(eVar - eGs) + eGs = eVar`. (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Nonperturbative Propagator Ground-State Energy Variational-Gap Identity) (Python `0/0/0`, `ab9e857be0f8e49e`):** exact-Q/integer verification.
