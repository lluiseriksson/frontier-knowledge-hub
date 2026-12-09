"""Exact-Q verifier for arXiv:2612.10747 (Action Chunking Third-Difference Jerk Metric)."""
from fractions import Fraction
import hashlib
import json

PAPER = "arXiv:2612.10747"
TITLE = "How Smooth Can Real-Time Action Chunking Be? Success--Smoothness Trade-offs of Inference-Time Guidance"


def third_diff(seq: list[Fraction], k: int) -> Fraction:
    return seq[k + 3] - 3 * seq[k + 2] + 3 * seq[k + 1] - seq[k]


def check_jerk_quadratic_annihilation() -> dict:
    # Eq. (eq:jerk): J_bar = 1/(T-3) * sum ||a_{k+3} - 3*a_{k+2} + 3*a_{k+1} - a_k||^2
    # Any quadratic trajectory a(t) = c0 + c1*t + c2*t^2 has EXACT zero discrete jerk everywhere!
    c0, c1, c2 = Fraction(3, 5), Fraction(-2, 3), Fraction(7, 4)
    traj = [c0 + c1 * t + c2 * t * t for t in range(8)]
    jerks = [third_diff(traj, k) for k in range(5)]
    assert all(j == 0 for j in jerks)
    mean_sq = sum(j * j for j in jerks) / len(jerks)
    assert mean_sq == 0
    return {"name": "jerk_quadratic_annihilation", "mean_sq_jerk": str(mean_sq), "pass": True}


def check_jerk_cubic_constant_response() -> dict:
    # Cubic polynomial a(t) = a3 * t^3 has constant 3rd forward difference equal to 6 * a3
    a3 = Fraction(2, 5)
    traj = [a3 * (t ** 3) for t in range(7)]
    jerks = [third_diff(traj, k) for k in range(4)]
    assert all(j == 6 * a3 for j in jerks)
    return {"name": "jerk_cubic_constant_response", "jerk_val": str(jerks[0]), "pass": True}


def check_jerk_translation_and_linearity() -> dict:
    # Shift invariance & linearity + mean-squared jerk nonnegativity
    a = [Fraction(1, 2), Fraction(3, 4), Fraction(1, 3), Fraction(5, 6), Fraction(2, 1)]
    shift = Fraction(11, 3)
    a_shifted = [x + shift for x in a]
    j1 = [third_diff(a, k) for k in range(2)]
    j2 = [third_diff(a_shifted, k) for k in range(2)]
    assert j1 == j2
    mean_sq = sum(j * j for j in j1) / 2
    assert mean_sq >= 0
    return {"name": "jerk_translation_and_linearity", "mean_sq": str(mean_sq), "pass": True}


def main() -> None:
    checks = [
        check_jerk_quadratic_annihilation(),
        check_jerk_cubic_constant_response(),
        check_jerk_translation_and_linearity(),
    ]
    payload = {"paper": PAPER, "title": TITLE, "checks": checks}
    cert_sha256 = hashlib.sha256(json.dumps(payload, sort_keys=True).encode("utf-8")).hexdigest()
    print(f"CHECKS={len(checks)}")
    print(f"CERT_SHA256={cert_sha256}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
