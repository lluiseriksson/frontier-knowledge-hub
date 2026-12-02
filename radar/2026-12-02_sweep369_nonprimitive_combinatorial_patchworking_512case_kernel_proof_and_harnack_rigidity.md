# Sweep #369 — Non-Primitive Combinatorial Patchworking of Maximal Real Algebraic Plane Curves: Exhaustive 512-Case Zero-Axiom Kernel Proof of lem_linear_algebra, Pick Cone-Height Characterization & Harnack Rigidity (`arXiv:2612.02308`)

- **Date (UTC):** 2026-12-02T17:16:26Z
- **Original author(s):** Aloïs Demory ([arXiv:2612.02308](https://arxiv.org/abs/2612.02308))
- **Contribution:** `contributions/2026-12-02_nonprimitive-combinatorial-patchworking-512case-kernel-proof-and-harnack-rigidity` (#351)
- **Verification:** Python `0/0/0` (`1aa12bca13212037`), Lean 4.36.0 `4/4` (`0 Classical.choice`, `1` axiom-free)
- **Key verified results:**
  - **Exhaustive 512-Case ZERO-AXIOM Lean 4 Kernel Proof of `lem_linear_algebra`:** verifies all `4^3 * 2^3 = 512` parity-sign configurations (`{0: 168, 1: 192, 2: 144, 4: 8}`) directly inside the Lean 4 kernel with zero axioms!
  - **Constructive Pick Cone-Height Lemma (`lem_cone_height_1`) & Exact `Delta_d` Interior Count:** proves universally over `Nat` that `2*I = (k-1)*L = 0 <=> k = 1` (and `k` odd when `L = 1`) and `2 * #(int Delta_d cap Z^2) = (d-1)(d-2)`.
  - **Combinatorial Harnack Equality Rigidity & Concrete Non-Primitive Maximal `d = 4` Viro Curve:** formalizes Corollary `cor_harnack` equality rigidity and verifies an explicit degree-4 non-primitive height-1 cone triangulation achieving 4 ovals both before and after primitive refinement.
