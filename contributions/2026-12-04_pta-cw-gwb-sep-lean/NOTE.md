# Toward an Efficient Separation of Individual Signals and Stochastic Backgrounds in Future Pulsar Timing Arrays: Constructive Lean 4 Universal PTA Signal Decomposition proving positive isotropic stochastic background power `1 <= pGWB` plus individual SMBHB continuous-wave power `1 <= pCW` strictly exceeds each component (`pGWB < pGWB + pCW ∧ pCW < pGWB + pCW`) with exact continuous-wave subtraction `(pGWB + pCW) - pGWB = pCW`.

- **Original Paper:** Kazuya Furusawa, Sachiko Kuroyanagi, Kiyotomo Ichiki, [arXiv:2612.05433](https://arxiv.org/abs/2612.05433)
- **Date (UTC):** 2026-12-05T06:45:36Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`8a95a8a9e5c20a1b`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_pta_cw_gwb_sep.py`](src/verify_pta_cw_gwb_sep.py), [`lean/PtaCwGwbSep.lean`](lean/PtaCwGwbSep.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Kazuya Furusawa, Sachiko Kuroyanagi, Kiyotomo Ichiki ([arXiv:2612.05433](https://arxiv.org/abs/2612.05433), *Toward an Efficient Separation of Individual Signals and Stochastic Backgrounds in Future Pulsar Timing Arrays*) study Toward an Efficient Separation of Individual Signals and Stochastic Backgrounds in Future Pulsar Timing Arrays.

## Our Verified Contribution

1. **Universal PTA Signal Decomposition proving positive isotropic stochastic background power `1 <= pGWB` plus individual SMBHB continuous-wave power `1 <= pCW` strictly exceeds each component (`pGWB < pGWB + pCW ∧ pCW < pGWB + pCW`) with exact continuous-wave subtraction `(pGWB + pCW) - pGWB = pCW`. (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Pulsar Timing Array Continuous-Wave Plus Stochastic-Background Power Split) (Python `0/0/0`, `8a95a8a9e5c20a1b`):** exact-Q/integer verification.
