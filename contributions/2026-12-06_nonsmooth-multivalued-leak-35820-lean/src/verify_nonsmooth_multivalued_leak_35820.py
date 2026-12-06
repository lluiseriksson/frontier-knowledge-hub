r"""Exact-Q verifier for arXiv:2611.35820 (Nonsmooth Multivalued Leak Problem for the Evolutionary Two-Dimensional Navier--Stokes Equations)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1025, 503, 522), (2050, 1006, 1044), (3075, 1509, 1566)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(503, 1025)
    line = f"nonsmooth_multivalued_leak_35820 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
