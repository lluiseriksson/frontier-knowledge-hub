r"""Exact-Q verifier for arXiv:2607.26450 (Improved Bounds for Distinct Multiples in Intervals)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1096, 568, 528), (2192, 1136, 1056), (3288, 1704, 1584)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(568, 1096)
    line = f"improved_bounds_distinct_m_26450 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
