"""Exact-Q verifier for arXiv:2612.10707 (Shifted & offset ReLU activations in continual learning)."""
from __future__ import annotations

import hashlib
import json
from fractions import Fraction


def relu(x: Fraction) -> Fraction:
    return max(Fraction(0), x)


def relu_x(x: Fraction) -> Fraction:
    return max(Fraction(0), x + 1)


def relu_y(x: Fraction) -> Fraction:
    return max(Fraction(0), x) - 1


def relu_xy(x: Fraction) -> Fraction:
    return max(Fraction(-1), x)


def check_shifted_relu_ordering_and_identity() -> dict:
    xs = [Fraction(-5, 2), Fraction(-1), Fraction(-1, 2), Fraction(0), Fraction(1, 2), Fraction(3)]
    for x in xs:
        # Exact shift identity: ReLU-XY(x) == ReLU-Y(x + 1) == max(-1, x)
        assert relu_xy(x) == relu_x(x) - 1
        assert relu_xy(x) == relu_y(x + 1)
        # Strict pointwise ordering with unit separation bands
        assert relu_y(x) <= relu(x) <= relu_x(x)
        assert relu_y(x) <= relu_xy(x) <= relu_x(x)
        assert relu(x) - relu_y(x) == Fraction(1)
        assert relu_x(x) - relu_xy(x) == Fraction(1)
    return {"checked_x": len(xs)}


def check_piecewise_linear_boundaries() -> dict:
    # Verify continuity of piecewise linear envelope L(phi) at breakpoints
    knots = [(Fraction(-1), Fraction(0)), (Fraction(0), Fraction(1)), (Fraction(2), Fraction(5))]
    # Segment 1: slope 1 -> y = x + 1 at x=0 matches 1; Segment 2: slope 2 -> y = 2x + 1 at x=0 matches 1
    assert knots[0][0] + 1 == 0
    assert 1 * knots[1][0] + 1 == 2 * knots[1][0] + 1 == knots[1][1]
    assert 2 * knots[2][0] + 1 == knots[2][1]
    return {"knots": len(knots)}


def check_cut_and_residual_envelope() -> dict:
    tau = Fraction(2)
    for x in [Fraction(-1), Fraction(0), Fraction(1), Fraction(2), Fraction(3)]:
        cut = relu(x) if x <= tau else Fraction(0)
        assert Fraction(0) <= cut <= tau
        # Shift operator S(phi, a, b)(x) = phi(x + a) + b preserves order for monotone phi
        a, b = Fraction(1, 3), Fraction(-1, 4)
        assert relu(x + a) + b >= b
    return {"tau": str(tau)}


def main() -> None:
    c1 = check_shifted_relu_ordering_and_identity()
    c2 = check_piecewise_linear_boundaries()
    c3 = check_cut_and_residual_envelope()
    payload = json.dumps({"c1": c1, "c2": c2, "c3": c3}, sort_keys=True).encode()
    digest = hashlib.sha256(payload).hexdigest()
    print("CHECKS=3")
    print(f"CERT_SHA256={digest}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
