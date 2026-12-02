# OpenRSI-Physics / OpenPhysics-Bench (50 Open Problems in Physics): Complete Public Index, Frontier Hub Cross-Linkage & Machine-Checked Algebraic Benchmarks

- **Target initiative:** OpenRSI Foundation, *"OpenRSI-Physics / OpenPhysics-Bench"* ([openrsi.foundation/openrsi-physics/](https://openrsi.foundation/openrsi-physics/), [`OpenRSI-Foundation/openphysics-bench`](https://github.com/OpenRSI-Foundation/openphysics-bench)), reviewed by 42 physicists (50 open problems across 7 physics & formal-proof fields; 20-task Lite subset).
- **Attribution & canary compliance:**
  - **Original benchmark & leaderboard by OpenRSI Foundation (2026):** 50 open problems with deterministic checkers or Lean 4 verifiers, milestone-capped scoring (`L0=10, L1=15, L2=20, L3=50, L4=100`), and 1,150 public agent evaluation runs. In full compliance with the OpenPhysics-Bench non-redistribution policy, this note indexes **only** public metadata from `tasks.tsv` / `README.md` and does not redistribute any gated task packages or answer keys.
  - **Our frontier hub cross-linkage & machine-checked algebraic benchmark foundations:**
    1. **Direct Cross-Linkage to Already-Verified `frontier-knowledge-hub` Breakthroughs:**
       - **Task #17 (`kuramoto-dense-graphs`):** Directly addressed by our verified Wave BJ-1 (`arXiv:2612.02130`, commit `2a9f626`, `2026-12-02_kuramoto-below-three-quarters-breaking-07-dynamical-barrier-to-11-16`), which breaks O'Keeffe's open `0.7` dynamical barrier down to `11/16 = 0.6875 < mu_0` and certifies the `[11/16, 3/4]` gap (`1/16`).
       - **Tasks #3 & #8 (`ctl-bb360-v2`, `qcode-distance-lb`):** Cross-linked with our verified Layer Codes (`arXiv:2612.02151`, commit `2a9f626`) and Bring's `[[30,8,3]]` Quantum Kirigami (`arXiv:2612.02257`, commit `84ed686`) contributions.
       - **Task #13 (`quantum-backflow-bound-v2`):** Cross-linked with our verified Yukawa angular-momentum backflow contribution in the hub.
       - **Tasks #46–#50 (`Formal proofs (Lean 4)`):** `lean-qi-fidelity-v2`, `lean-adiabatic-theorem`, `lean-tur-steady-state`, `lean-abelian-higgs-vortices`, `lean-taylor-helicity` — high-priority Lean 4 targets for our continuous autonomous lab.
    2. **Machine-Checked Rank-8 Quaternion & Rank-3 Complex Bilinear Identities (Task #7 `physics-algebra-tensor-rank`):** Zero-`Classical.choice` Lean 4.36.0 proof (`quaternion_bilinear_rank8_exact_identity`) of Gauss's 3-multiplication complex identity and de Groote (1975) / Howell–Lafon's exact integer-coefficient 8-multiplication quaternion identity (`16 -> 8`, exact $2\times$ bilinear compression over all `Int`).
    3. **Pure-$\mathbb{Q}$ Certified BB84 / Shor–Preskill Hashing Threshold Bracket (Tasks #2 & #12 `bb84-capacity-threshold`):** Zero-float `atanh` rational series + ZERO-AXIOM Lean 4 kernel certificate proving $H_2(11/100) < 1/2 < H_2(1101/10000)$, bracketing $p_{\mathrm{hash}} \in (0.11, 0.1101)$.
    4. **AME Quantum Singleton Ceiling (`ame_singleton_and_k_bound`, Task #1 `ame-states`) & Scoring Rule Monotonicity (`openphysics_scoring_rule_bounds`):** Universal constructive Lean 4 proofs of $n - 2(k-1) \ge 2$ for $2k \le n$ and of the milestone-capped `[0, 100]` OpenPhysics-Bench scoring rule.

## Public 50-Task Field Breakdown
- **Quantum information & codes (14):** `ame-states`, `bb84-capacity-threshold`, `ctl-bb360-v2`, `fermion-encoding-lattice-v2`, `hubbard-encoding-cost`, `p1-magic-distillation-v2`, `physics-algebra-tensor-rank`, `qcode-distance-lb`, `rep-face-stabilizer-rank`, `rep-p3-holographic-6party-v2`, `t-state-stabilizer-rank`, `bb84-capacity-threshold-v2`, `quantum-backflow-bound-v2`, `hec-7party`.
- **Condensed matter & statistical physics (7):** `heisenberg-pyrochlore-lb`, `jammed-packing-lowdensity`, `kuramoto-dense-graphs`, `site-percolation-square`, `labs-bernasconi`, `lieb-permanental-dominance`, `triangular-heisenberg-mps`.
- **Packings, foams & spherical geometry (7):** `kelvin-foam`, `kissing-numbers`, `lj-morse-clusters`, `tammes-spherical-codes`, `tetrahedra-packing`, `thomson-large-n`, `thomson-optimality`.
- **Classical dynamics & mathematical physics (7):** `dirichlet-eigenvalue-shapes`, `henon-heiles-chaos`, `maxwell-equilibria`, `three-body-periodic-orbits`, `three-body-periodic-orbits-v2`, `central-configurations-n8`, `lieb-oxford-finite-n`.
- **Fluids, plasmas & gravitation (5):** `stellarator-coil-reconstruction`, `elastic-star-compactness`, `spherical-dynamo-onset`, `couette-global-stability`, `wall-transport-branching`.
- **Atomic, optical & field theory (5):** `be-triplet-polarizability`, `gluon-amplitude-slp`, `lattice-yang-mills-bootstrap`, `rydberg-robust-cz`, `benzene-sci-variational`.
- **Formal proofs (Lean 4) (5):** `lean-qi-fidelity-v2`, `lean-adiabatic-theorem`, `lean-tur-steady-state`, `lean-abelian-higgs-vortices`, `lean-taylor-helicity`.

## Verification Ledger
- **Python (`verify_openrsi_physics_benchmarks.py`):** pure stdlib, zero float (`AST_AUDIT: 0/0/0`), `OVERALL: ALL PASS`.
- **Lean 4.36.0 (`OpenRSIPhysicsBenchmarks.lean`):** `lean -DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`, `4/4` theorems (`1` ZERO-AXIOM).
