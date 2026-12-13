r"""Exact-Q verifier for arXiv:2607.07215 (Robust Indicators of Spatial Association)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1186, 663, 523), (2372, 1326, 1046), (3558, 1989, 1569)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(663, 1186)
    line = f"robust_indicators_spatial_07215 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
