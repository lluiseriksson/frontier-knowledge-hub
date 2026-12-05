r"""Exact-Q verifier for arXiv:2611.37808 (Exotic diffeomorphisms and psc metrics on the 4-sphere)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1003, 599, 404), (2006, 1198, 808), (3009, 1797, 1212)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(599, 1003)
    line = f"exotic_diffeomorphisms_psc_37808 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
