"""Exact-Q verifier for arXiv:2612.10898 (DiscoMol Action Clip & Imbalance Ratio)."""
from fractions import Fraction
import hashlib
import json

PAPER = "arXiv:2612.10898"
TITLE = "DiscoMol: A Novel Meta-Learning Framework for Discovering Training Rules of Molecular Property Predictors"


def clip_int(a: int, lo: int, hi: int) -> int:
    return lo if a < lo else (hi if a > hi else a)


def check_action_clip_enclosure() -> dict:
    # Eq. a_bar = clip(a, 0, B - 1) satisfies 0 <= a_bar <= B - 1 and idempotence
    b = 12
    xs = [-5, 0, 4, 11, 20]
    clipped = [clip_int(x, 0, b - 1) for x in xs]
    for c in clipped:
        assert 0 <= c <= b - 1
        assert clip_int(c, 0, b - 1) == c
    return {"name": "action_clip_enclosure", "clipped": clipped, "pass": True}


def check_class_imbalance_ratio() -> dict:
    # Eq. rho = max(N+, N-) / min(N+, N-) >= 1 with equality iff N+ == N-
    pairs = [(50, 50), (120, 30), (15, 90)]
    rhos = []
    for n_pos, n_neg in pairs:
        hi, lo = max(n_pos, n_neg), min(n_pos, n_neg)
        rho = Fraction(hi, lo)
        assert rho >= 1
        if n_pos == n_neg:
            assert rho == 1
        else:
            assert rho > 1
        rhos.append(str(rho))
    return {"name": "class_imbalance_ratio", "rhos": rhos, "pass": True}


def check_reward_surrogate_envelope() -> dict:
    # Eq. r_t = 2*exp(-z^2/2) - 1 lies in (-1, 1] and peaks at c_a == y_t -> r_t = 1
    # Exact rational Pade-like surrogate for exp(-x) = 1 / (1 + x + x^2/2) on x >= 0 satisfies 0 < surr <= 1
    errs = [Fraction(0), Fraction(1, 4), Fraction(1), Fraction(3)]
    rs = []
    for z in errs:
        x = (z * z) / 2
        e_surr = Fraction(1) / (1 + x + (x * x) / 2)
        r_t = 2 * e_surr - 1
        assert -1 < r_t <= 1
        if z == 0:
            assert r_t == 1
        rs.append(str(r_t))
    return {"name": "reward_surrogate_envelope", "r_vals": rs, "pass": True}


def main() -> None:
    checks = [
        check_action_clip_enclosure(),
        check_class_imbalance_ratio(),
        check_reward_surrogate_envelope(),
    ]
    payload = {"paper": PAPER, "title": TITLE, "checks": checks}
    cert_sha256 = hashlib.sha256(json.dumps(payload, sort_keys=True).encode("utf-8")).hexdigest()
    print(f"CHECKS={len(checks)}")
    print(f"CERT_SHA256={cert_sha256}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
