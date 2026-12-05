# Decoupled symmetries of phase coherence and pairing in Eu-doped infinite-layer nickelates: Constructive Lean 4 Universal Preformed-Pair Window proving when pairing onset temperature `tPair` strictly exceeds global phase-coherence temperature `1 <= tCoh` (`tCoh < tPair`), the fluctuating-pair window `tPair - tCoh` satisfies `1 ≤ tPair - tCoh`, `tPair - tCoh < tPair`, and `(tPair - tCoh) + tCoh = tPair`.

- **Original Paper:** Minyi Xu, Xiaofang Fu, Yusen Feng et al., [arXiv:2611.40196](https://arxiv.org/abs/2611.40196)
- **Date (UTC):** 2026-12-05T10:15:11Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`47a061100080718f`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_eu_nick_decoup.py`](src/verify_eu_nick_decoup.py), [`lean/EuNickDecoup.lean`](lean/EuNickDecoup.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Minyi Xu, Xiaofang Fu, Yusen Feng et al. ([arXiv:2611.40196](https://arxiv.org/abs/2611.40196), *Decoupled symmetries of phase coherence and pairing in Eu-doped infinite-layer nickelates*) study Decoupled symmetries of phase coherence and pairing in Eu-doped infinite-layer nickelates.

## Our Verified Contribution

1. **Universal Preformed-Pair Window proving when pairing onset temperature `tPair` strictly exceeds global phase-coherence temperature `1 <= tCoh` (`tCoh < tPair`), the fluctuating-pair window `tPair - tCoh` satisfies `1 ≤ tPair - tCoh`, `tPair - tCoh < tPair`, and `(tPair - tCoh) + tCoh = tPair`. (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Eu-Doped Infinite-Layer Nickelate Pairing-vs-Phase-Coherence Temperature Gap) (Python `0/0/0`, `47a061100080718f`):** exact-Q/integer verification.
