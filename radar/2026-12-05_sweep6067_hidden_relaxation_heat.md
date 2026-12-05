# Sweep #6067 — Hidden Relaxation Modes & Cumulant-Order Selection in Heat Fluctuations (`arXiv:2612.04840`, Cycle #437)

- **Date:** 2026-12-05
- **Paper:** *Relaxation Beyond the State: Selecting Hidden Modes in Heat Fluctuations*, `arXiv:2612.04840` (`quant-ph`)
- **Contribution:** [#5891 — `contributions/2026-12-05_hidden_relaxation_heat/NOTE.md`](../contributions/2026-12-05_hidden_relaxation_heat/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-05-6092` | **Lemma ID:** `LEM-2026-12-05-333315797`
- **Verification:** **CLEAN PASS** — OVERALL: ALL PASS (python -W error, zero floats, 20 Lean thms, 0 sorry, 0 Classical.choice) (SHA-256 `a9c91e33d4db5deef942e071079d4ca3bbccf854001bae0d7cb522095bf247fc`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
Verified 3-level detailed balance, eigenvectors over Q(sqrt(385)), stationary cold heat current 17/366, slow variance residue A2 in [-0.04525, -0.04515], and cold-current cancellation g* in [0.0315610, 0.0315611].
Confirmed symbolic order-4 Taylor-jet cumulant selection identities F_X(0)=F_X'(0)=0, A_3=u_3-3*a_1*v_2, and A_4=u_4-4*a_1*v_3-6*a_2*v_2 plus Q(sqrt(4705)) 3-4-5 Davies qutrit resolvent A_2(0,0)=2*sqrt(4705)/14115 and Y_y counting darkness.
Formalized 20 zero-axiom Lean 4.36.0 theorems (7,700/7,700 milestone) covering general 3-level eigenvector annihilation, projector orthogonality jets, two-direction cancellation, and Davies qutrit coherence laws.
