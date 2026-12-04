"""Exact-Q verifier for arXiv:2612.06032 (Autonomous humanoid archery concentric target-ring squared-radius nesting)."""
import hashlib
from fractions import Fraction

def main():
    # Any arrow landing inside inner ring (dx^2 + dy^2 <= r1^2) with r1 < r2 strictly lands inside outer ring r2^2
    shots = [(3, 4, 5, 10), (0, 2, 5, 10), (-4, 3, 5, 10)]
    for dx, dy, r1, r2 in shots:
        d2 = dx * dx + dy * dy
        assert d2 <= r1 * r1 < r2 * r2
    r = Fraction(3 * 3 + 4 * 4, 10 * 10)
    line = f"hum_archery shots={len(shots)} rad2_ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
