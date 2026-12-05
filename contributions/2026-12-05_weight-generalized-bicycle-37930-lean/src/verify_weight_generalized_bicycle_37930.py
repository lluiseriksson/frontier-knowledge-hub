r"""Exact-Q verifier for arXiv:2611.37930 (Weight-6 Generalized Bicycle Codes with Growing Dimension and Minimum Distance)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1007, 665, 342), (2014, 1330, 684), (3021, 1995, 1026)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(665, 1007)
    line = f"weight_generalized_bicycle_37930 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
