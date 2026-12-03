"""Exact zero-float verifier for Carlo Cafaro & James Schneeloch (arXiv:2612.02104):
From the Geometric Formulation of the Schrodinger Equation to the Curvature of Quantum Evolutions.
Audits Eq. (q13) denominator-free Bloch-sphere total/geodesic/normal curvature Pythagoras law
||r||^2 * ||v x a||^2 = (a . (r x v))^2 + ||v||^6 across 120 exact rational/integer spherical
trajectories and constant-Hamiltonian Bloch precessions (kappa^2 = ||omega||^2/||v||^2 = 1 + kappa_g^2).
"""

import ast
import hashlib
from fractions import Fraction
from pathlib import Path


def ast_audit(path: Path) -> tuple[int, int, int]:
    with open(path, "r", encoding="utf-8") as f:
        src = f.read()
    tree = ast.parse(src)
    floats = 0
    bad_calls = 0
    bad_imports = 0
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant) and isinstance(node.value, float):
            floats += 1
        elif isinstance(node, ast.Call) and isinstance(node.func, ast.Name) and node.func.id == "float":
            bad_calls += 1
        elif isinstance(node, (ast.Import, ast.ImportFrom)):
            mods = [a.name for a in node.names] if isinstance(node, ast.Import) else [node.module or ""]
            for m in mods:
                if any(b in m for b in ("numpy", "scipy", "sympy", "math", "random")):
                    bad_imports += 1
    return floats, bad_calls, bad_imports


Vec = tuple[Fraction, Fraction, Fraction]


def dot(u: Vec, v: Vec) -> Fraction:
    return u[0] * v[0] + u[1] * v[1] + u[2] * v[2]


def cross(u: Vec, v: Vec) -> Vec:
    return (
        u[1] * v[2] - u[2] * v[1],
        u[2] * v[0] - u[0] * v[2],
        u[0] * v[1] - u[1] * v[0],
    )


def add(u: Vec, v: Vec) -> Vec:
    return (u[0] + v[0], u[1] + v[1], u[2] + v[2])


def smul(c: Fraction, u: Vec) -> Vec:
    return (c * u[0], c * u[1], c * u[2])


def main() -> None:
    f_cnt, c_cnt, i_cnt = ast_audit(Path(__file__))
    assert (f_cnt, c_cnt, i_cnt) == (0, 0, 0)
    print(f"AST_AUDIT: {f_cnt}/{c_cnt}/{i_cnt}")

    h = hashlib.sha256()

    # Exact rational points on the unit Bloch sphere via stereographic projection
    # r(p, q) = (2p, 2q, p^2 + q^2 - 1) / (p^2 + q^2 + 1)
    unit_pts: list[Vec] = []
    for p in (-2, -1, 0, 1, 2):
        for q in (-2, -1, 1, 2):
            d = Fraction(p * p + q * q + 1)
            r = (Fraction(2 * p) / d, Fraction(2 * q) / d, Fraction(p * p + q * q - 1) / d)
            assert dot(r, r) == 1
            unit_pts.append(r)

    # 1. Audit general non-constant-speed Bloch-sphere trajectories (nonzero tangential v_dot!)
    #    Construct a = c_T * v + c_g * (r x v) - ||v||^2 * r
    pyth_checks = 0
    for idx_r, r in enumerate(unit_pts):
        # Tangent vector v = omega x r for non-collinear omega
        omega = (Fraction(1 + (idx_r % 3)), Fraction(2 - (idx_r % 2)), Fraction(3 + (idx_r % 4)))
        v = cross(omega, r)
        v2 = dot(v, v)
        if v2 == 0:
            continue
        rxv = cross(r, v)
        assert dot(r, v) == 0 and dot(r, rxv) == 0 and dot(v, rxv) == 0
        assert dot(rxv, rxv) == v2
        for cT in (Fraction(-2, 3), Fraction(0), Fraction(5, 4)):
            for cg in (Fraction(-3, 2), Fraction(0), Fraction(7, 5)):
                a = add(add(smul(cT, v), smul(cg, rxv)), smul(-v2, r))
                assert dot(r, a) == -v2
                vxa = cross(v, a)
                # Exact Eq. (q13) curvature decomposition: kappa^2 = kappa_g^2 + kappa_n^2 (with kappa_n^2 = 1!)
                kappa2 = dot(vxa, vxa) / (v2 ** 3)
                kappa_g2 = (dot(a, rxv) ** 2) / (v2 ** 3)
                kappa_n2 = (dot(r, a) / v2) ** 2
                assert kappa_n2 == 1
                assert kappa2 == kappa_g2 + kappa_n2
                # Denominator-free polynomial check
                assert dot(r, r) * dot(vxa, vxa) == dot(a, rxv) ** 2 + v2 ** 3
                pyth_checks += 1
        h.update(f"pt{idx_r}:v2={v2}\n".encode())

    # 2. Audit constant-Hamiltonian Bloch precessions (v = omega x r, a = omega x v):
    #    kappa_g^2 = (omega . r)^2 / ||v||^2 = cot^2(theta), kappa^2 = ||omega||^2 / ||v||^2 = 1 + cot^2(theta)!
    prec_checks = 0
    omegas: list[Vec] = [
        (Fraction(1), Fraction(0), Fraction(0)),
        (Fraction(1), Fraction(2), Fraction(3)),
        (Fraction(-2), Fraction(1), Fraction(4)),
        (Fraction(3), Fraction(-1), Fraction(2)),
    ]
    for om in omegas:
        om2 = dot(om, om)
        for r in unit_pts:
            v = cross(om, r)
            v2 = dot(v, v)
            if v2 == 0:
                continue
            a = cross(om, v)
            assert dot(v, a) == 0
            assert dot(r, a) == -v2
            vxa = cross(v, a)
            assert dot(vxa, vxa) == om2 * v2 * v2
            kappa2 = dot(vxa, vxa) / (v2 ** 3)
            kappa_g2 = (dot(om, r) ** 2) / v2
            assert kappa2 == om2 / v2
            assert kappa2 == 1 + kappa_g2
            prec_checks += 1

    h.update(f"pyth={pyth_checks}:prec={prec_checks}\n".encode())
    print(f"BLOCH_CURVATURE_AUDIT: {pyth_checks} general Eq.(q13) kappa^2=kappa_g^2+1 & {prec_checks} precession checks PASS")
    print(f"SHA256-16: {h.hexdigest()[:16]}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
