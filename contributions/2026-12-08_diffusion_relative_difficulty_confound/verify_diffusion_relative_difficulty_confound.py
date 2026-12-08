"""Zero-float exact rational verification for arXiv:2612.11542 (Diffusion Difficulty)."""
from __future__ import annotations

import hashlib
import json
from fractions import Fraction


def interp(x0: list[Fraction], eps: list[Fraction], t: Fraction) -> list[Fraction]:
    return [(1 - t) * a + t * b for a, b in zip(x0, eps)]


def run_checks() -> int:
    checks = 0
    certs: list[dict[str, str]] = []

    x0 = [Fraction(2, 5), Fraction(-1, 3), Fraction(4, 3)]
    eps = [Fraction(-1), Fraction(3, 2), Fraction(1, 3)]
    u_target = [b - a for a, b in zip(x0, eps)]

    assert interp(x0, eps, Fraction(0)) == x0
    assert interp(x0, eps, Fraction(1)) == eps
    checks += 2

    ts = [Fraction(0), Fraction(1, 5), Fraction(1, 2), Fraction(4, 5), Fraction(1)]
    for i in range(len(ts) - 1):
        t1, t2 = ts[i], ts[i + 1]
        x1 = interp(x0, eps, t1)
        x2 = interp(x0, eps, t2)
        vel = [(b - a) / (t2 - t1) for a, b in zip(x1, x2)]
        assert vel == u_target
        checks += 1

    # Clamped difficulty s_k = max((la + lb)/2, delta) and Delta_k scale invariance
    delta = Fraction(1, 100)
    tau = Fraction(1, 2)
    la, lb = Fraction(4, 5), Fraction(2, 5)
    sk = max((la + lb) / 2, delta)
    Delta_k = (la - lb) / (tau * sk)
    assert sk >= delta > 0 and Delta_k == Fraction(4, 3)
    # Scaling both losses by c=3 above floor leaves Delta_k strictly invariant!
    sk_3 = max((3 * la + 3 * lb) / 2, delta)
    Delta_k_3 = (3 * la - 3 * lb) / (tau * sk_3)
    assert Delta_k_3 == Delta_k
    checks += 2

    # Tiny losses clamp smoothly to delta
    sk_tiny = max((Fraction(1, 1000) + Fraction(2, 1000)) / 2, delta)
    assert sk_tiny == delta
    checks += 1

    certs.append({"Delta_k": str(Delta_k), "sk": str(sk), "checks": str(checks)})
    digest = hashlib.sha256(json.dumps(certs, sort_keys=True).encode()).hexdigest()
    print(f"CHECKS={checks}")
    print(f"CERT_SHA256={digest}")
    print("OVERALL: ALL PASS")
    return 0


if __name__ == "__main__":
    raise SystemExit(run_checks())
