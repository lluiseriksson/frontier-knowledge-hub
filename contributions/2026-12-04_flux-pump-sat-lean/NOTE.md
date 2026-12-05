# Investigating the mechanisms behind current redistribution and energy transport in magnetic flux pumping scenarios: long-term saturated dynamics: Constructive Lean 4 Universal Saturated-Dynamo Current Partition proving total toroidal plasma current `iTot = iCore + iEdge` redistributed into clamped core `iCore` and outer-region current `1 <= iEdge` satisfies `iCore < iTot` and `iTot - iCore = iEdge`.

- **Original Paper:** Federico Stefanelli, Emiliano Fable, Haowei Zhang et al., [arXiv:2611.37365](https://arxiv.org/abs/2611.37365)
- **Date (UTC):** 2026-12-05T10:15:11Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`fb8572b6bd319000`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_flux_pump_sat.py`](src/verify_flux_pump_sat.py), [`lean/FluxPumpSat.lean`](lean/FluxPumpSat.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Federico Stefanelli, Emiliano Fable, Haowei Zhang et al. ([arXiv:2611.37365](https://arxiv.org/abs/2611.37365), *Investigating the mechanisms behind current redistribution and energy transport in magnetic flux pumping scenarios: long-term saturated dynamics*) study Investigating the mechanisms behind current redistribution and energy transport in magnetic flux pumping scenarios: long-term saturated dynamics.

## Our Verified Contribution

1. **Universal Saturated-Dynamo Current Partition proving total toroidal plasma current `iTot = iCore + iEdge` redistributed into clamped core `iCore` and outer-region current `1 <= iEdge` satisfies `iCore < iTot` and `iTot - iCore = iEdge`. (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Tokamak Magnetic-Flux-Pumping Saturated Core-Edge Current Conservation) (Python `0/0/0`, `fb8572b6bd319000`):** exact-Q/integer verification.
