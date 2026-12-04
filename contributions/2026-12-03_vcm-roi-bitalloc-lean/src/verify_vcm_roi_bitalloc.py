#!/usr/bin/env python3
"""Exact-Q verifier for arXiv:2612.01327 (Task-adaptive local rate control for VCM)."""
import hashlib
from fractions import Fraction

def main() -> None:
    b_fg, b_bg, delta = Fraction(400, 1), Fraction(600, 1), Fraction(250, 1)
    w_fg, w_bg = Fraction(9, 10), Fraction(1, 10)
    u_before = w_fg * b_fg + w_bg * b_bg
    u_after = w_fg * (b_fg + delta) + w_bg * (b_bg - delta)
    assert (b_fg + delta) + (b_bg - delta) == b_fg + b_bg
    assert u_after - u_before == (w_fg - w_bg) * delta
    assert u_after > u_before
    lines = [f"budget={b_fg + b_bg} u_before={u_before} u_after={u_after} gain={u_after - u_before}"]
    digest = hashlib.sha256("\n".join(lines).encode()).hexdigest()[:16]
    print("\n".join(lines))
    print(f"SHA256-16: {digest}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
