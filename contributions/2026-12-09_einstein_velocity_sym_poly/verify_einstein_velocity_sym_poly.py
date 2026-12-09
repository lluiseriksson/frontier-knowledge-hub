"""Exact-Q verifier for arXiv:2612.10766 (Relativistic Velocity Addition & Symmetric Polynomials)."""
from fractions import Fraction
import hashlib
import json

PAPER = "arXiv:2612.10766"
TITLE = "Relativistic Velocity Addition, Symmetric Polynomials, and a Probabilistic Interpretation"


def einstein_add(u: Fraction, v: Fraction) -> Fraction:
    return (u + v) / (Fraction(1) + u * v)


def check_subluminal_closure_and_factorization() -> dict:
    pairs = [
        (Fraction(1, 2), Fraction(2, 3)),
        (Fraction(-3, 5), Fraction(4, 7)),
        (Fraction(0), Fraction(5, 9)),
    ]
    outs = []
    for u, v in pairs:
        w = einstein_add(u, v)
        assert abs(w) < Fraction(1)
        lhs = Fraction(1) - w * w
        rhs = (Fraction(1) - u * u) * (Fraction(1) - v * v) / ((Fraction(1) + u * v) ** 2)
        assert lhs == rhs > 0
        outs.append(str(w))
    return {"name": "subluminal_closure_and_factorization", "sums": outs, "pass": True}


def check_associativity_and_rapidity_product() -> dict:
    vs = [Fraction(1, 3), Fraction(1, 4), Fraction(2, 5)]
    v_left = einstein_add(einstein_add(vs[0], vs[1]), vs[2])
    v_right = einstein_add(vs[0], einstein_add(vs[1], vs[2]))
    assert v_left == v_right
    cayley = lambda x: (Fraction(1) + x) / (Fraction(1) - x)
    prod_cayley = cayley(vs[0]) * cayley(vs[1]) * cayley(vs[2])
    assert cayley(v_left) == prod_cayley
    return {"name": "associativity_and_rapidity_product", "v_tot": str(v_left), "exp_2phi": str(prod_cayley), "pass": True}


def check_nonnegative_cone_preservation() -> dict:
    vs = [Fraction(1, 5), Fraction(0), Fraction(3, 8)]
    tot = Fraction(0)
    for v in vs:
        assert Fraction(0) <= v < Fraction(1)
        tot = einstein_add(tot, v)
    assert Fraction(0) < tot < Fraction(1)
    assert einstein_add(Fraction(0), Fraction(0)) == Fraction(0)
    return {"name": "nonnegative_cone_preservation", "tot": str(tot), "pass": True}


def main() -> None:
    checks = [
        check_subluminal_closure_and_factorization(),
        check_associativity_and_rapidity_product(),
        check_nonnegative_cone_preservation(),
    ]
    payload = {"paper": PAPER, "title": TITLE, "checks": checks}
    cert_sha256 = hashlib.sha256(json.dumps(payload, sort_keys=True).encode("utf-8")).hexdigest()
    print(f"CHECKS={len(checks)}")
    print(f"CERT_SHA256={cert_sha256}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
