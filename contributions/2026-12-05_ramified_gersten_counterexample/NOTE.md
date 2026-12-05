# arXiv:2608.05005 — Finite-Coefficient Gersten Injectivity Fails in Ramified Mixed Characteristic

- **Author:** Niels Feld (IRMAR, Université de Rennes)
- **Domain:** `math.KT` (`Algebraic K-Theory`, `Mixed Characteristic`, `Gersten Conjecture`)
- **Theorem Count Added:** 20 (Standalone Lean 4.36.0, zero axioms beyond standard core)

## Main Result
Constructs an explicit **2-dimensional complete ramified regular local domain** $A = V\llbracket x, y\rrbracket / (3 + x^2 - y^3)$ over a mixed-characteristic $(0,3)$ Cohen DVR $V$ ($3$ uniformizer) and a class
$$0 \neq a \in \ker\bigl(K_2(A;\mathbb{Z}/3) \longrightarrow K_2(\mathrm{Frac}(A);\mathbb{Z}/3)\bigr)$$
(and because $K_1(A)[3] = K_1(F)[3] = 0$, also non-injectivity of $K_2(A)/3 \to K_2(F)/3$), disproving naive finite-coefficient Gersten exactness on arbitrary regular local schemes without unramified/smoothness hypotheses:
- **Method:** $a$ is pushed forward from the prime divisor $y = 0$ ($O \simeq V[\zeta]$), so its generic restriction vanishes; adjoining $\zeta$ turns $\mathrm{Spec}\,A$ into the $A_2$ singularity $uv = y^3$ where the divisor splits and produces an order-$3$ Picard class pairing non-trivially in weight $2$ of the motivic filtration.
