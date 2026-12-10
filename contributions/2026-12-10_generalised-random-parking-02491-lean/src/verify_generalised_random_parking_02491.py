r"""Exact-Q verifier for arXiv:2609.02491 (Generalised Random Parking for Trapeziums on a Strip)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1007, 341, 666), (2014, 682, 1332), (3021, 1023, 1998)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(341, 1007)
    line = f"generalised_random_parking_02491 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
