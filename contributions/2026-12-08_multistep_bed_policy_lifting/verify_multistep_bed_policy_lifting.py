"""Zero-float exact rational verification for arXiv:2612.11654 (Multistep BED)."""
from __future__ import annotations

import hashlib
import json
from fractions import Fraction


def run_checks() -> int:
    checks = 0
    certs: list[dict[str, str]] = []

    # Two-step binary experiment tree: theta in {0, 1}, prior p = (1/2, 1/2)
    # Actions at t=1 and t=2 choose between {0, 1}
    p_theta = [Fraction(1, 2), Fraction(1, 2)]
    # Outcome distributions under design pi_d at t=1 (obs y1 in {0,1}), t=2 (obs y2 in {0,1})
    # Joint probabilities P(theta, y1, y2)
    joint = {
        (0, 0, 0): Fraction(3, 10), (0, 0, 1): Fraction(1, 10), (0, 1, 0): Fraction(1, 20), (0, 1, 1): Fraction(1, 20),
        (1, 0, 0): Fraction(1, 20), (1, 0, 1): Fraction(1, 20), (1, 1, 0): Fraction(1, 10), (1, 1, 1): Fraction(3, 10),
    }
    assert sum(joint.values()) == 1
    assert sum(v for (th, _, _), v in joint.items() if th == 0) == p_theta[0]
    assert sum(v for (th, _, _), v in joint.items() if th == 1) == p_theta[1]
    checks += 1

    # Stage t=1 pointwise Bayes risk (0-1 loss) and stage t=2 pointwise Bayes risk
    lam1, lam2 = Fraction(1, 3), Fraction(2, 3)
    efl1 = Fraction(0)
    for y1 in (0, 1):
        p0 = sum(v for (th, a, _), v in joint.items() if th == 0 and a == y1)
        p1 = sum(v for (th, a, _), v in joint.items() if th == 1 and a == y1)
        efl1 += min(p0, p1)
    efl2 = Fraction(0)
    for y1 in (0, 1):
        for y2 in (0, 1):
            p0 = joint[(0, y1, y2)]
            p1 = joint[(1, y1, y2)]
            efl2 += min(p0, p1)
    assert efl2 <= efl1  # Blackwell information refinement
    efl_ms = lam1 * efl1 + lam2 * efl2
    # Verify exact equality against global adapted joint infimum over (a1(y1), a2(y1, y2))
    best_a1 = {y1: 0 if sum(v for (th, a, _), v in joint.items() if th == 1 and a == y1)
                      < sum(v for (th, a, _), v in joint.items() if th == 0 and a == y1) else 1
               for y1 in (0, 1)}
    best_a2 = {(y1, y2): 0 if joint[(1, y1, y2)] < joint[(0, y1, y2)] else 1
               for y1 in (0, 1) for y2 in (0, 1)}
    traj_risk = sum(
        p * (lam1 * (1 if best_a1[y1] != th else 0) + lam2 * (1 if best_a2[(y1, y2)] != th else 0))
        for (th, y1, y2), p in joint.items()
    )
    assert traj_risk == efl_ms
    checks += 1
    certs.append({"efl1": str(efl1), "efl2": str(efl2), "efl_ms": str(efl_ms)})

    payload = json.dumps({"checks": checks, "certs": certs}, sort_keys=True).encode()
    digest = hashlib.sha256(payload).hexdigest()
    print(f"CHECKS={checks}")
    print(f"CERT_SHA256={digest}")
    print("OVERALL: ALL PASS")
    return 0


if __name__ == "__main__":
    raise SystemExit(run_checks())
