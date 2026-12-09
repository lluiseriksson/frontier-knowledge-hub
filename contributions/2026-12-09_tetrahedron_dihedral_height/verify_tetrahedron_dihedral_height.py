"""Exact-Q verifier for arXiv:2612.10770 (Tetrahedron Dihedral Projection & Height Bisection)."""
from fractions import Fraction
import hashlib
import json

PAPER = "arXiv:2612.10770"
TITLE = "The Height Function Bisection Theorem for Convex Tetrahedra"


def dot(u: tuple[Fraction, ...], v: tuple[Fraction, ...]) -> Fraction:
    return sum(a * b for a, b in zip(u, v))


def sub(u: tuple[Fraction, ...], v: tuple[Fraction, ...]) -> tuple[Fraction, ...]:
    return tuple(a - b for a, b in zip(u, v))


def scale(c: Fraction, u: tuple[Fraction, ...]) -> tuple[Fraction, ...]:
    return tuple(c * a for a in u)


def check_dihedral_normal_orthogonality() -> dict:
    # Eq. u_i = (v_{i+2} - v1) - <v_{i+2}-v1, h>/||h||^2 * h satisfies <u_i, h> = 0
    v1 = (Fraction(0), Fraction(0), Fraction(0))
    v2 = (Fraction(2), Fraction(0), Fraction(0))
    v3 = (Fraction(1), Fraction(2), Fraction(1))
    v4 = (Fraction(1), Fraction(-1), Fraction(-2))
    h = sub(v2, v1)
    hh = dot(h, h)
    d1, d2 = sub(v3, v1), sub(v4, v1)
    u1 = sub(d1, scale(dot(d1, h) / hh, h))
    u2 = sub(d2, scale(dot(d2, h) / hh, h))
    assert dot(u1, h) == 0
    assert dot(u2, h) == 0
    assert dot(u1, u2) == Fraction(-4) < 0  # obtuse dihedral angle cos(theta) < 0
    return {"name": "dihedral_normal_orthogonality", "u1_dot_u2": str(dot(u1, u2)), "pass": True}


def check_pythagorean_projection_identity() -> dict:
    # ||d||^2 = ||u||^2 + <d, h>^2 / ||h||^2
    h = (Fraction(3), Fraction(1), Fraction(-2))
    d = (Fraction(2), Fraction(5), Fraction(1))
    hh = dot(h, h)
    dh = dot(d, h)
    u = sub(d, scale(dh / hh, h))
    assert dot(u, h) == 0
    assert dot(d, d) == dot(u, u) + (dh * dh) / hh
    return {"name": "pythagorean_projection_identity", "u_sq": str(dot(u, u)), "pass": True}


def check_planar_cross_reduction() -> dict:
    # In 2D edge projection along h=(h1,h2): <perp(d), perp(e)> = ||h||^2 * cross(h, d) * cross(h, e)
    h1, h2 = Fraction(3), Fraction(4)
    d1, d2 = Fraction(1), Fraction(5)
    e1, e2 = Fraction(4), Fraction(1)
    hh = h1 * h1 + h2 * h2
    ud = (hh * d1 - (d1 * h1 + d2 * h2) * h1, hh * d2 - (d1 * h1 + d2 * h2) * h2)
    ue = (hh * e1 - (e1 * h1 + e2 * h2) * h1, hh * e2 - (e1 * h1 + e2 * h2) * h2)
    cd = h1 * d2 - h2 * d1
    ce = h1 * e2 - h2 * e1
    assert ud[0] * ue[0] + ud[1] * ue[1] == hh * cd * ce < 0
    return {"name": "planar_cross_reduction", "inner": str(ud[0] * ue[0] + ud[1] * ue[1]), "pass": True}


def main() -> None:
    checks = [
        check_dihedral_normal_orthogonality(),
        check_pythagorean_projection_identity(),
        check_planar_cross_reduction(),
    ]
    payload = {"paper": PAPER, "title": TITLE, "checks": checks}
    cert_sha256 = hashlib.sha256(json.dumps(payload, sort_keys=True).encode("utf-8")).hexdigest()
    print(f"CHECKS={len(checks)}")
    print(f"CERT_SHA256={cert_sha256}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
