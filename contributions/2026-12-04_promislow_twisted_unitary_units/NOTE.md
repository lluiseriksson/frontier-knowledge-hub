# Twisted-Unitary Units in the Integral Group Ring of the Promislow Group (`arXiv:2612.05945`)

**Source:** Laurent Bartholdi & Roman Mikhailov, *Twisted-unitary units in the integral group ring of the Promislow group*, `arXiv:2612.05945` (`math.GR`).

## Summary of Direct Integral Group-Ring Certification & Structural Discovery

We implement the entire integral group ring $\mathbb{Z}[P]$ of the Promislow group $P = \langle a, b \mid a^{-1} b^2 a = b^{-2}, b^{-1} a^2 b = a^{-2} \rangle$ from scratch in pure-stdlib zero-float Python ([verify_promislow_twisted_unitary_units.py](src/verify_promislow_twisted_unitary_units.py), zero Sage, zero matrices, zero rational fractions) and formalize the group-ring algebra, exact 20-term $\kappa$ kernel check, and universal ring-theoretic proofs in 20 zero-dependency constructive Lean 4.36.0 theorems ([PromislowTwistedUnitaryUnits.lean](lean/PromislowTwistedUnitaryUnits.lean), `-DwarningAsError=true`, `0 sorry`, `0 Classical.choice`).

1. **Direct Two-Sided $\mathbb{Z}[P]$ Multiplication of the 1,087-Term Twisted-Unitary Unit $\alpha$:**
   - Directly constructs $\kappa$ (`20` terms, **all 20 coefficients $\pm 1$**, coset counts `[4, 6, 4, 6]`, certified via exact division by central $\mu = 1 + z + z^{-1}$ in both Python and Lean 4 kernel `T9`–`T10`), $\xi$ (`183` terms, cosets `[43, 60, 44, 36]`), and $\alpha = 1 + y^4(y - 1)(\xi_a a + \xi_c c)\xi^\dagger$ (`1,087` terms, `219` coefficients equal to $\pm 1$, $\max|c_g| = 60$, $\|\alpha\|_1 = 8{,}361$, $\|\alpha\|_2^2 = 162{,}049$).
   - Directly multiplies the full 1,087-term integral elements in $\mathbb{Z}[P]$ to certify BOTH $\alpha \alpha^\dagger = \alpha^\dagger \alpha = 1$ and $\alpha^* \alpha^\phi = \alpha^\phi \alpha^* = 1$, as well as $\nu \alpha = \xi^\tau \xi^\dagger$ and $\alpha \xi = \xi^\tau$.
2. **NEW Structural Discovery — Exact Vanishing-$b$-Coset Law ($\alpha_b \equiv 0$):**
   - Decomposing $\alpha$ by transversal cosets $\{1, a, b, c\}$ reveals **$(377, 308, 0, 402)$** — the entire $b$-coset of $\alpha$ vanishes identically!
   - **Algebraic Proof (`T14`):** Writing $\xi = (\theta^2 + \theta - 3) + f_0 + gb + \xi_{\mathrm{odd}}$, all three non-scalar pieces $f_0, gb, \xi_{\mathrm{odd}}$ are skew-adjoint ($\eta^\dagger = -\eta$), and $f_0$ **anticommutes with $b$** ($b f_0 + f_0 b = 0 \implies f_0 (gb) + (gb) f_0 = 0$). Hence the $b$-coset of $\xi_{\mathrm{even}} \xi_{\mathrm{even}}^\dagger$ vanishes identically; since $\xi \xi^\dagger = \nu \in \mathbb{Z}[y^{\pm 1}]$ has zero $b$-coset, this forces $[(\xi_{\mathrm{odd}})^2]_b = 0$ (all `313` terms of $\xi_{\mathrm{odd}}^2$ lie purely in the $1$-coset!), which in turn forces $\alpha_b \equiv 0$.
3. **Hand-Proof Reductions & Modular $\mathbb{F}_p[P]$ Support Spectrum:**
   - Directly certifies both hand-proof reductions (`mod z - 1`: $\kappa \equiv (y^{-1}-1)c$, $\xi_1 \equiv y^2 + y - 1 + y^{-1} + y^{-2}$; `mod x - 1`: $\xi_a \equiv (y - y^{-1})(1 + y^{-1})(1 + z^{-1})(z - z^{-1})(z - 1 + z^{-1})$) and $\alpha \equiv 1 \pmod{y - 1}$.
   - Computes exact support sizes of the image of $\alpha$ in $\mathbb{F}_p[P]$: **`433`** (`p = 2`, directly verified twisted-unitary in $\mathbb{F}_2[P]$!), **`823`** (`p = 3`), **`997`** (`p = 5`), **`1,045`** (`p = 7`), **`1,071`** (`p = 11`), **`1,065`** (`p = 13`).
4. **Universal Constructive Lean 4.36.0 Algebra (`T1`–`T20`):**
   - Proves universally over ALL normal-form elements of $P$: group associativity (`T2`), two-sided inverse & defining relations (`T3`), involution homomorphism $\phi$ (`T4`), anti-involution $\dagger = *\phi$ (`T5`), and $\dagger$-commuting automorphism $\tau$ (`T6`), together with direct $\mathbb{Z}[P]$-kernel certification of $\mu \kappa = (1 + y^{-1}\gamma)\rho(1 + \gamma)$ and $\kappa^\dagger \kappa = \kappa \kappa^\dagger = \theta - 2$ (`T9`–`T10`), universal noncommutative intertwining/unitarity/vanishing-$b$-coset theorems (`T12`–`T14`), and untwisted-unitary obstruction (`T19`).

## Artifacts

- Python verifier: `src/verify_promislow_twisted_unitary_units.py` (`python -W error`, `OVERALL: ALL PASS`, SHA-256 `6ce4f720120e68dd9ea697f90cb8094f7461d62fa75990eb87e2753acff22ccb`)
- Deterministic certificate: `certificates/promislow_twisted_unitary_units_cert.json`
- Lean 4.36.0 proof: `lean/PromislowTwistedUnitaryUnits.lean` (`20/20` theorems, `0 sorry`, `0 warnings`, `0 Classical.choice`)
