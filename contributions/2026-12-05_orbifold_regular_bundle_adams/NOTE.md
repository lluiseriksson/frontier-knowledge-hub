# Regular Bundles on Orbifolds: A Short Proof of Presentability (arXiv:2609.08125)

- **Authors:** Enrique Becerra, Ernesto Lupercio (CINVESTAV)
- **Core Results:**
  - **Explicit Regular Bundle Theorem (`Theorem A`):** For any Hausdorff second-countable smooth orbifold `X` without boundary (possibly noncompact, disconnected, ineffective) with `dim X <= n` and `|G_x| <= B` for all full stabilizers `G_x`, constructs a smooth Hermitian complex vector bundle `E -> X` of explicit rank `R(n, B) = L * prod_{s=1}^{t(n)} ((1 + L)^s - 1)` (where `L = lcm(1, ..., B)`, `t(n) = max{0, floor((n-1)/2)}`, `R(n, 1) = 1`) such that every fibre `E_x ~= C[G_x]^{oplus R(n,B)/|G_x|}` is a positive multiple of the regular representation.
  - **Unitary Quotient Presentability (`Corollary B`):** The unitary frame bundle `M` presents `X ~= [M / U(R(n, B))]` via a smooth proper locally free action on a manifold of dimension `dim X + R(n, B)^2` (compact iff `|X|` is compact).
  - **Adams Cancellation Mechanism:** Uses the `(1 + L)`-th Adams operation `psi^{1+L}` (which fixes every stabilizer character since `1 + L == 1 mod |G_x|` while scaling `tilde{K}^0(S^{2s})` by `(1+L)^s`) to cancel attaching obstructions skeleton-by-skeleton without cell-count dependence.
- **Verification:** `verify_orbifold_regular_bundle_adams.py` + `OrbifoldRegularBundleAdams.lean` (20 theorems, 0 bad axioms, Lean 4.36.0).