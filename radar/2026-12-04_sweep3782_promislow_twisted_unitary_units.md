# Sweep #3782 — Direct $\mathbb{Z}[P]$ Certification, Vanishing-$b$-Coset Law & Constructive Lean 4 Formalization of Bartholdi–Mikhailov's Twisted-Unitary Promislow Unit (`arXiv:2612.05945`)

- **Date:** 2026-12-04
- **Paper:** Laurent Bartholdi & Roman Mikhailov, *Twisted-unitary units in the integral group ring of the Promislow group*, `arXiv:2612.05945` (`math.GR`)
- **Contribution:** [#3681 — `contributions/2026-12-04_promislow_twisted_unitary_units/NOTE.md`](../contributions/2026-12-04_promislow_twisted_unitary_units/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-04-3805` | **Lemma ID:** `LEM-2026-12-04-333315648`
- **Verification:** Pure-stdlib zero-float exact verifier `OVERALL: ALL PASS` (`3894 ms`, SHA-256 `6ce4f720120e68dd9ea697f90cb8094f7461d62fa75990eb87e2753acff22ccb`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Contributions
1. **Direct Integral Group-Ring Verification (Zero Sage, Zero Matrices):** Constructs $\kappa$ (`20` terms, all $\pm 1$, cosets `[4,6,4,6]`), $\xi$ (`183` terms, cosets `[43,60,44,36]`), and $\alpha$ (`1,087` terms, `219` coeffs $= \pm 1$, $\max|c|=60$, $L^1=8361$, $L^2\text{-sq}=162049$) purely inside $\mathbb{Z}[P]$, verifying directly by two-sided integral multiplication that $\alpha\alpha^\dagger = \alpha^\dagger\alpha = 1$ and $\alpha^*\alpha^\phi = \alpha^\phi\alpha^* = 1$.
2. **NEW Vanishing-$b$-Coset Structural Law ($\alpha_b \equiv 0$):** Discovers and proves that $f_0 = \xi_1 - (\theta^2+\theta-3)$ anticommutes with $b$ ($b f_0 + f_0 b = 0$), killing the $b$-coset of $\xi_{\mathrm{even}}\xi_{\mathrm{even}}^\dagger$ and forcing $[(\xi_{\mathrm{odd}})^2]_b = 0$ (all `313` terms in the $1$-coset!) and $\alpha_b \equiv 0$ (exact coset split `[377, 308, 0, 402]`).
3. **Hand-Proof Reductions, $\mathbb{F}_p[P]$ Spectrum & Constructive Lean 4 Core:** Certifies both `mod (z-1)` and `mod (x-1)` hand proofs, computes $\mathbb{F}_p[P]$ support sizes (`433, 823, 997, 1045, 1071, 1065` for $p=2,3,5,7,11,13$, directly verifying the 433-term unit in $\mathbb{F}_2[P]$), and proves universally in Lean 4: Promislow associativity, $\phi$, $\dagger$, $\tau$, exact 20-term $\kappa$ divisibility & two-sided norm $\kappa^\dagger\kappa = \kappa\kappa^\dagger = \theta - 2$, intertwining, unitarity, and vanishing-$b$-coset theorem.
