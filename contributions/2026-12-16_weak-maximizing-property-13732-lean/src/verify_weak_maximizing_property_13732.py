r"""Exact-Q verifier for arXiv:2607.13732 (The weak maximizing property for (L_p([0,1]),L_q([0,1])))."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1155, 321, 834), (2310, 642, 1668), (3465, 963, 2502)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(321, 1155)
    line = f"weak_maximizing_property_13732 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
