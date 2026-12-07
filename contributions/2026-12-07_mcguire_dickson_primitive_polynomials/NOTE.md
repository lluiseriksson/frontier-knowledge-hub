# Primitive Polynomials over Finite Fields of the form $D_n(x,a)-b$ (arXiv:2612.07665)

- **Author:** Gary McGuire (`math.NT`)
- **Pure-stdlib zero-float verifier:** [verify_mcguire_dickson_primitive_polynomials.py](verify_mcguire_dickson_primitive_polynomials.py) — `114/114` exact polynomial, finite-field, and primitive-order checks pass (`CERT_SHA256=16ac6e05ed4d88a011919c47f5a81ec95d57fadda5566c59357bf419f62b951b`).
  - Verifies Dickson polynomial recurrence vs closed forms $D_3(x,a)=x^3-3ax$, $D_5(x,a)=x^5-5ax^3+5a^2x$, exact functional identity $D_n(u+a/u,a)=u^n+a^n/u^n$ (`lem:minpoly`), fibre collision rules (`lem:fibres`) over $\mathbb{F}_{13}, \mathbb{F}_{17}$, and even-degree obstruction $D_{2k}(x,a)=D_k(x,a)^2$ in characteristic $2$.
  - Verifies `thm:main` threshold behavior: documents small-$q < q_0(3)$ exceptions at $q=5,7,13$ ($a=1$) and constructs exact primitive witnesses $D_3(x,a)-b$ for every $a \in \mathbb{F}_q^\times$ across $q \in \{11, 17, 19, 23\}$, plus $D_5(x,a)-b$ for every $a \in \mathbb{F}_q^\times$ over $q \in \{11, 19\}$.
- **Lean 4.36.0 kernel:** [McGuireDicksonPrimitivePolynomials.lean](lean/McGuireDicksonPrimitivePolynomials.lean) — `20/20` constructive zero-import theorems (`BAD_AXIOMS=0`, zero `sorry`, zero warnings).
