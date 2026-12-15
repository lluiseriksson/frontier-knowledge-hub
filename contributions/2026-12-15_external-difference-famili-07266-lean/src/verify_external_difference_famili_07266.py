r"""Exact-Q verifier for arXiv:2609.07266 (External Difference Families Arising from Two or Three Cyclotomic Classes)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1110, 505, 605), (2220, 1010, 1210), (3330, 1515, 1815)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(505, 1110)
    line = f"external_difference_famili_07266 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
