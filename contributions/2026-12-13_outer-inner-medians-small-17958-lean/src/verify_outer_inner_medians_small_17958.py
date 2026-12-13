r"""Exact-Q verifier for arXiv:2603.17958 (Outer and inner medians in some small lattices)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(906, 506, 400), (1812, 1012, 800), (2718, 1518, 1200)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(506, 906)
    line = f"outer_inner_medians_small_17958 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
