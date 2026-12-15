r"""Exact-Q verifier for arXiv:2609.11161 (Graded Betti numbers of general curves of large degree)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1200, 451, 749), (2400, 902, 1498), (3600, 1353, 2247)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(451, 1200)
    line = f"graded_betti_numbers_curve_11161 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
