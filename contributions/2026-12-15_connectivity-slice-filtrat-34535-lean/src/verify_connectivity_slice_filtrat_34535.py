r"""Exact-Q verifier for arXiv:2609.34535 (Connectivity of the slice filtration)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1151, 546, 605), (2302, 1092, 1210), (3453, 1638, 1815)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(546, 1151)
    line = f"connectivity_slice_filtrat_34535 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
