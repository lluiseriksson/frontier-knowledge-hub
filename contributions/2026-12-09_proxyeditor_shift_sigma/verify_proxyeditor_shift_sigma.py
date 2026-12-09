"""Exact-Q verifier for arXiv:2612.10888 (ProxyEditor Shifted Time Schedule)."""
from fractions import Fraction
import hashlib
import json

PAPER = "arXiv:2612.10888"
TITLE = "ProxyEditor: Learning Task-Agnostic Video Editing via Edit-Local Executable 3D Proxies"


def shifted_sigma(u: Fraction, s: Fraction) -> Fraction:
    # Eq. (eq:shifted_sigma): sigma(u) = (s*u) / (1 + (s - 1)*u) = (s*u) / ((1 - u) + s*u)
    return (s * u) / (1 + (s - 1) * u)


def check_shifted_sigma_enclosure() -> dict:
    s_vals = [Fraction(1, 2), Fraction(1), Fraction(3), Fraction(5)]
    u_vals = [Fraction(0), Fraction(1, 4), Fraction(1, 2), Fraction(3, 4), Fraction(1)]
    table = []
    for s in s_vals:
        row = [shifted_sigma(u, s) for u in u_vals]
        assert row[0] == 0 and row[-1] == 1
        for i in range(len(row) - 1):
            assert 0 <= row[i] < row[i + 1] <= 1
        if s == 1:
            assert row == u_vals
        table.append([str(x) for x in row])
    return {"name": "shifted_sigma_enclosure", "table": table, "pass": True}


def check_schedule_inverse_duality() -> dict:
    # Inverting s -> 1/s flips sigma(1-u, 1/s) == 1 - sigma(u, s)
    s = Fraction(4)
    u = Fraction(1, 3)
    lhs = shifted_sigma(1 - u, Fraction(1) / s)
    rhs = 1 - shifted_sigma(u, s)
    assert lhs == rhs
    return {"name": "schedule_inverse_duality", "lhs": str(lhs), "rhs": str(rhs), "pass": True}


def check_semigroup_composition() -> dict:
    # Composing schedule shift s1 then s2 equals single shift s1*s2
    u = Fraction(2, 5)
    s1, s2 = Fraction(3, 2), Fraction(5, 3)
    comp = shifted_sigma(shifted_sigma(u, s1), s2)
    direct = shifted_sigma(u, s1 * s2)
    assert comp == direct
    return {"name": "semigroup_composition", "val": str(comp), "pass": True}


def main() -> None:
    checks = [
        check_shifted_sigma_enclosure(),
        check_schedule_inverse_duality(),
        check_semigroup_composition(),
    ]
    payload = {"paper": PAPER, "title": TITLE, "checks": checks}
    cert_sha256 = hashlib.sha256(json.dumps(payload, sort_keys=True).encode("utf-8")).hexdigest()
    print(f"CHECKS={len(checks)}")
    print(f"CERT_SHA256={cert_sha256}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
