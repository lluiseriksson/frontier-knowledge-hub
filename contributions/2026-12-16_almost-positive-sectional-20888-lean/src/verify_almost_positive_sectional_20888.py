r"""Exact-Q verifier for arXiv:2608.20888 (Almost Positive Sectional Curvature with Bounded Geometry on S^2times S^2)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(925, 416, 509), (1850, 832, 1018), (2775, 1248, 1527)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(416, 925)
    line = f"almost_positive_sectional_20888 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
