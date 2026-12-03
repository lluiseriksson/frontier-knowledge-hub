# Sweep #499 — Proof-Fallacy Correction for Theorem 6.4, Example 4 Conjugacy Fix, Infinite Non-LUB Family, & Dihedral B-Group Classification (`arXiv:2612.00643`)

- **Date:** 2026-12-03
- **Contribution:** `#482` (`contributions/2026-12-03_burnside_prime_spec_sharp`)
- **Opportunity / Lemma:** `OPP-2026-12-03-528` / `LEM-2026-12-03-14752`
- **Target:** Serge Bouc, J. Miguel Calderon & Nadia Romero (`arXiv:2612.00643`)
- **Headline Upgrades & Corrections:**
  1. **Critical Refutation & Repair of Theorem 6.4's Proof:** Exposed the topological fallacy in Theorem 6.4's published proof (conflating localness — every two nonempty *closed* sets intersect at `J` — with irreducibility — every two nonempty *open* sets intersect!), formalized the minimal 3-point local reducible sober counterexample `X={p1,p2,m}`, proved the corrected Theorem 6.4 via Corollary 5.3 (integrality: `0` is the unique generic point), and answered Section 6's open question (`Spec(A)` irreducible whenever `sqrt(0)` is prime; unique maximal ideal gives connectedness).
  2. **Example 4 Conjugacy-Class Fix & Infinite Non-LUB Family:** Proved zero-GAP that `S_3 x D_20` has `4` normal saturating subgroups including **3 pairwise non-conjugate B-subgroups of order 60** (`1` `D_60` + `2` distinct normal copies of `S_3 x D_10`, correcting the paper's 'conjugate to K or L' claim!), and generalized Example 4 to the infinite family `(D_{2p}, D_{4q})` (`3 <= p < q` odd primes) with minimal B-bounds `D_{4pq}` (`#inv = 2pq+1, |Z|=2`) vs `D_{2p} x D_{2q}` (`#inv = pq+p+q, |Z|=1`), certifying `(3,5)` (order `60`) & `(3,7)` (order `84`).
  3. **Dihedral B-Group Classification (`n=2..16`):** Certified via exact `Q`-valued Mobius sums `m_{G,N}` that `D_{2n}` is a B-group iff `n` is squarefree (`p^2 | n` forces Frattini obstruction `m = +1 != 0`).
  4. **Zero-GAP Example 1 & Constructive Theorem 4.8:** Certified `D_12`, `S_3 x S_3`, `D_12 x S_3` (`m=-1`, `5` saturating classes in `S_3 x D_12`) and formalized Prop. 4.5 & Theorem 4.8 universally for arbitrary posets with **zero axioms** in Lean 4.36.0.
- **Verification:** Pure-stdlib zero-float verifier `ALL PASS` (SHA-256 `4e04a49e43351ee0aecf4d6cf0ff4817dbe11ad5f10636e6b2e874c88964bfca`) + `20/20` Lean 4.36.0 theorems (`17` axiom-free, `-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`, `2.34s`).
