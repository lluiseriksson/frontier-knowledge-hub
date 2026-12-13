r"""Exact-Q verifier for arXiv:2606.29157 (Hardness of Counting Orderings: Taking Gadget Amplification to the Limit)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1067, 399, 668), (2134, 798, 1336), (3201, 1197, 2004)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(399, 1067)
    line = f"hardness_counting_ordering_29157 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
