# Basin Probabilities & Noncomputability in Replicator Dynamics: Constructive Lean 4 Universal 3-Strategy Simplex Conservation, RPS Zero-Sum Hamiltonian H = x1*x2*x3 Conservation & Zero-Axiom [] Nash Kernel

- **Original Paper:** Daisuke Hirota, [arXiv:2612.02944](https://arxiv.org/abs/2612.02944)
- **Date (UTC):** 2026-12-03T11:43:37Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`86fe4ccc844e5496`), Lean 4.36.0 `3/3` (**`1` axiom-free `[]`**, `0 Classical.choice`)
- **Files:** [`src/verify_replicator_dynamics_rps_conservation.py`](src/verify_replicator_dynamics_rps_conservation.py), [`lean/ReplicatorDynamicsRPSConservation.lean`](lean/ReplicatorDynamicsRPSConservation.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Daisuke Hirota ([arXiv:2612.02944](https://arxiv.org/abs/2612.02944), *When Basin Probabilities Become Noncomputable in Replicator Dynamics*) investigates computability boundaries for basin-of-attraction probabilities in evolutionary replicator dynamics.

## Our Verified Contribution

1. **Universal 3-Strategy Simplex Tangency/Probability Conservation `sum x_i (D*f_i - Fbar) = 0`, Universal Zero-Sum Rock-Paper-Scissors Average-Fitness & Hamiltonian `H = x1*x2*x3` Conservation + Zero-Axiom `[]` Interior Nash Kernel (Lean 4 `3/3`, `1` axiom-free `[]`, `0 Classical.choice`):** proves constructively exact simplex invariance for arbitrary payoffs and exact volume/Hamiltonian conservation on RPS.
2. **4-State General-Payoff Simplex Conservation, RPS Hamiltonian `d(x1 x2 x3)/dt = 0` & KL-Entropy Constant-of-Motion Audit (Python `0/0/0`):** certifies exact Nash fixed point `(1/3, 1/3, 1/3)` and `dKL/dt = 0`.
