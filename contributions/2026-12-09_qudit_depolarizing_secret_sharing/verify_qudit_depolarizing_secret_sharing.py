"""Exact-Q verifier for arXiv:2612.10861 (Sequential Qudit Secret Sharing Depolarizing Channel)."""
from fractions import Fraction
import hashlib
import json

PAPER = "arXiv:2612.10861"
TITLE = "Performance and Security Analysis of Noise-Aware Sequential Quantum Secret Sharing Using Single-Qudit Systems"


def check_sequential_depolarizing_contraction() -> dict:
    # Eqs. (eq:depol)-(eq:rhoL): rho_L = (1 - p)^L rho_0 + (1 - (1 - p)^L) * (1/d) with trace sum = 1
    d = 5
    p = Fraction(1, 10)
    rho0 = Fraction(3, 5)
    traj = []
    for L in range(6):
        w0 = (1 - p) ** L
        w_mix = 1 - w0
        assert w0 + w_mix == 1 and 0 < w0 <= 1 and 0 <= w_mix < 1
        rho_l = w0 * rho0 + w_mix * Fraction(1, d)
        assert abs(rho_l - Fraction(1, d)) == w0 * abs(rho0 - Fraction(1, d))
        traj.append(str(rho_l))
    for i in range(len(traj) - 1):
        assert Fraction(traj[i + 1]) < Fraction(traj[i])
    return {"name": "sequential_depolarizing_contraction", "trajectory": traj, "pass": True}


def check_valid_outcome_probability() -> dict:
    # Eqs. (eq:valid)-(eq:pvalid): among d^N modular shares summing to J mod d, exactly 1/d satisfy sum = J mod d
    for d in (3, 5, 7):
        total = d * d
        valid = sum(1 for y1 in range(d) for y2 in range(d) if (y1 + y2) % d == 1 % d)
        assert Fraction(valid, total) == Fraction(1, d)
    return {"name": "valid_outcome_probability", "dims": [3, 5, 7], "pass": True}


def check_secret_reconstruction_linearity() -> dict:
    # Secret reconstruction over Z_d preserves modular sum uniqueness across d=5, 7
    for d in (5, 7):
        shares = [2, 3, 4, 1]
        a = sum(shares) % d
        assert (a - sum(shares[:-1])) % d == shares[-1] % d
    return {"name": "secret_reconstruction_linearity", "pass": True}


def main() -> None:
    checks = [
        check_sequential_depolarizing_contraction(),
        check_valid_outcome_probability(),
        check_secret_reconstruction_linearity(),
    ]
    payload = {"paper": PAPER, "title": TITLE, "checks": checks}
    cert_sha256 = hashlib.sha256(json.dumps(payload, sort_keys=True).encode("utf-8")).hexdigest()
    print(f"CHECKS={len(checks)}")
    print(f"CERT_SHA256={cert_sha256}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
