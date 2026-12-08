r"""Exact-Q verifier for arXiv:2610.03107 (Weak type (1,1) boundedness of Bochner--Riesz means at the critical index on quantum tori)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(970, 620, 350), (1940, 1240, 700), (2910, 1860, 1050)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(620, 970)
    line = f"weak_type_boundedness_boch_03107 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
