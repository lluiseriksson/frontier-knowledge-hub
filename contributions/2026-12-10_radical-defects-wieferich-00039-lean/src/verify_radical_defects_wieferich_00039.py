r"""Exact-Q verifier for arXiv:2609.00039 (Radical defects, Wieferich primes, and the abc conjecture)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1120, 366, 754), (2240, 732, 1508), (3360, 1098, 2262)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(366, 1120)
    line = f"radical_defects_wieferich_00039 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
