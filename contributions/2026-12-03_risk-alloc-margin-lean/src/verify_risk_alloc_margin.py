#!/usr/bin/env python3
"""Exact-Q verifier for arXiv:2612.02395 (Long-term risks of risk-based allocation)."""
import hashlib
from fractions import Fraction

def main() -> None:
    # Calibrated pool: sum(pred) == sum(true), but individual residuals have opposite signs
    pool = [
        (Fraction(120, 1), Fraction(90, 1)),   # profitable (+30)
        (Fraction(80, 1), Fraction(65, 1)),    # profitable (+15)
        (Fraction(100, 1), Fraction(145, 1)),  # costly (-45)
    ]
    assert sum(p - c for p, c in pool) == 0
    selected = [(p, c) for p, c in pool if p >= c]
    excluded = [(p, c) for p, c in pool if p < c]
    rent = sum(p - c for p, c in selected)
    unserved_loss = sum(c - p for p, c in excluded)
    assert rent == Fraction(45, 1)
    assert rent == unserved_loss
    lines = [f"pool_net=0 cherry_pick_rent={rent} unserved_deficit={unserved_loss}"]
    digest = hashlib.sha256("\n".join(lines).encode()).hexdigest()[:16]
    print("\n".join(lines))
    print(f"SHA256-16: {digest}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
