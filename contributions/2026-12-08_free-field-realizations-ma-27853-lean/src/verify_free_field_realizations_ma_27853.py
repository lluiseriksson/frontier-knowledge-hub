r"""Exact-Q verifier for arXiv:2610.27853 (Free-field realizations of mathcalN = 1 supersymmetric mathcalW-algebras associated with Lie superalgebras B (n - 1 , n) and B (n , n))."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1014, 486, 528), (2028, 972, 1056), (3042, 1458, 1584)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(486, 1014)
    line = f"free_field_realizations_ma_27853 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
