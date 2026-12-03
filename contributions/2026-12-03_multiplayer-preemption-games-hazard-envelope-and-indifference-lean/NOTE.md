# Symmetric Multiplayer Preemption Games: Constructive Lean 4 Aggregate First-Stopping Hazard Envelope (1, 2], N-Player Intensity Decay & Fudenberg-Tirole Indifference

- **Original Paper:** Soren Christensen & Facundo Oliu, [arXiv:2612.01589](https://arxiv.org/abs/2612.01589)
- **Date (UTC):** 2026-12-03T03:40:20Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`61024d4a64d850ae`), Lean 4.36.0 `4/4` (`0 Classical.choice`)
- **Files:** [`src/verify_multiplayer_preemption_games.py`](src/verify_multiplayer_preemption_games.py), [`lean/MultiplayerPreemptionGames.lean`](lean/MultiplayerPreemptionGames.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Soren Christensen and Facundo Oliu ([arXiv:2612.01589](https://arxiv.org/abs/2612.01589), *Symmetric multiplayer preemption games for Diffusions with absolutely continuous and singular stopping*) analyze symmetric mixed Markov preemption equilibria in N-player diffusion stopping games where opponents' stopping intensities induce a killed diffusion.

## Our Verified Contribution

1. **Aggregate First-Stopping Hazard Envelope `(1, 2]`, `N`-Player Intensity Decay & Preemption Indifference (Lean 4 `4/4`, `0 Classical.choice`):** Proves constructively for ALL `N >= 2`: (a) individual symmetric equilibrium stopping intensity `lambda_N = D / ((N-1)(L-F))` strictly decreases with `N` while opponent preemption hazard `(N-1) lambda_N = D/(L-F)` is `N`-invariant; (b) **sharp aggregate first-stopping hazard envelope**: `N / (N-1)` strictly decreases with `N` and lies in `(1, 2]`, attaining exact doubling `2 * Lambda_opp` **iff `N = 2`**; (c) exact 2-player Fudenberg-Tirole mixed preemption indifference `(L-F) M + (F-M) L = (L-M) F` with `p* = (L-F)/(L-M) in (0, 1)`; and (d) strict collision-penalty monotonicity (`M_2 < M_1 -> p*(M_2) < p*(M_1)`).
2. **Exact `N = 2..30` Hazard-Invariance & Fudenberg-Tirole Audit (Python `0/0/0`):** Audits `87` `N`-player equilibrium hazard evaluations across 3 payoff triples and `4` discrete Fudenberg-Tirole indifference/monotonicity cases.
