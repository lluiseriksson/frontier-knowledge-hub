"""Exact-Q audit for arXiv:2612.03916 (Bowen Sun, Nikolaos Pappas):
Semantic-aware scheduling in heterogeneous sensor networks:
virtual-queue Lyapunov drift bound & Lagrangian CAE pricing threshold."""
from fractions import Fraction
import hashlib

def vq_next(q: Fraction, a: Fraction, b: Fraction) -> Fraction:
    return max(Fraction(0), q + a - b)

def main():
    checks = []
    # Exact quadratic Lyapunov drift bound: (Q')^2 - Q^2 <= (a - b)^2 + 2*Q*(a - b)
    cases = [
        (Fraction(5, 2), Fraction(1, 1), Fraction(2, 5)),  # queue grows
        (Fraction(1, 5), Fraction(0, 1), Fraction(2, 5)),  # queue hits 0 floor
        (Fraction(3, 4), Fraction(1, 4), Fraction(1, 2)),  # queue drains
    ]
    slacks = []
    for q, a, b in cases:
        qp = vq_next(q, a, b)
        lhs = qp**2 - q**2
        rhs = (a - b)**2 + 2 * q * (a - b)
        assert lhs <= rhs
        slacks.append(rhs - lhs)
    assert slacks == [Fraction(0), Fraction(1, 25), Fraction(0)]
    checks.append(f"vq_drift_slacks={[str(s) for s in slacks]}")

    # Lagrangian DPP pricing rule: transmit iff V * dCAE > Q * c
    V = Fraction(10)
    Q = Fraction(3)
    c = Fraction(2)
    # High-value update dCAE = 4/5 -> V*dCAE = 8 > Q*c = 6 (transmit, net gain = 2)
    # Low-value update dCAE = 1/2 -> V*dCAE = 5 < Q*c = 6 (defer, net loss = -1)
    assert V * Fraction(4, 5) - Q * c == Fraction(2) > 0
    assert V * Fraction(1, 2) - Q * c == Fraction(-1) < 0
    checks.append("dpp_pricing:hi=+2,lo=-1")

    payload = "|".join(checks)
    digest = hashlib.sha256(payload.encode("utf-8")).hexdigest()[:16]
    print("SEMANTIC_SENSOR_DPP:", payload)
    print(f"SHA256-16: {digest}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
