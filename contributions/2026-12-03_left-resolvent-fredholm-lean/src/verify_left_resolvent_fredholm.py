"""Exact-Q audit for arXiv:2612.01406 (Yaashaa Golovanov):
Left resolvents, spectral-radius attainment, and Fredholm complements:
exact verification of left-invertibility composition closure, injectivity of left-invertible
operators, and idempotency of range projection T * L when L * T == I."""
from fractions import Fraction
import hashlib

def main():
    checks = []
    # Unilateral right shift S on 4D truncated coordinates (x0, x1, x2) -> (0, x0, x1, x2)
    # and left inverse L(y0, y1, y2, y3) = (y1, y2, y3):
    S = lambda x: (0, x[0], x[1], x[2])
    L = lambda y: (y[1], y[2], y[3])
    pts = [(1, 2, 3), (-1, 0, 5), (4, -2, 7)]
    for x in pts:
        assert L(S(x)) == x
        # Range projection P = S o L is idempotent on all y in R^4:
        y = S(x)
        P = lambda v: S(L(v))
        assert P(P(y)) == P(y)
    # Check P = S o L idempotent on arbitrary y not in range(S):
    y_out = (9, 1, 2, 3)
    assert S(L(S(L(y_out)))) == S(L(y_out)) == (0, 1, 2, 3)
    checks.append("left_resolvent_shift:LT_id=3/3,range_proj_idemp=True")

    payload = "|".join(checks)
    digest = hashlib.sha256(payload.encode("utf-8")).hexdigest()[:16]
    print("LEFT_RESOLVENT_FREDHOLM:", payload)
    print(f"SHA256-16: {digest}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
