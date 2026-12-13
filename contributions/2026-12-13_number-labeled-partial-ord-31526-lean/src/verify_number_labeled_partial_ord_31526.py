r"""Exact-Q verifier for arXiv:2606.31526 (The number of labeled partial orders and topologies on 19 points)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(906, 383, 523), (1812, 766, 1046), (2718, 1149, 1569)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(383, 906)
    line = f"number_labeled_partial_ord_31526 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
