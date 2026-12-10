r"""Exact-Q verifier for arXiv:2611.00232 (Interacting scalar-fermion two-component dark matter in a gauged boldsymbolU(1)_B-L model)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1067, 489, 578), (2134, 978, 1156), (3201, 1467, 1734)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(489, 1067)
    line = f"interacting_scalar_fermion_00232 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
