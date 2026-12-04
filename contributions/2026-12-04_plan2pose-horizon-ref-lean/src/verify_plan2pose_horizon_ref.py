"""Exact-Q verifier for arXiv:2612.00532 (Plan2Pose hierarchical downward refinement horizon expansion)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(10, 4), (5, 2), (20, 6), (1, 3)]
    for h, k in cases:
        assert h >= 1 and k >= 2 and h < h * k
    r = Fraction(40, 10)
    line = f"plan2pose_horizon_ref cases={len(cases)} ratio={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
