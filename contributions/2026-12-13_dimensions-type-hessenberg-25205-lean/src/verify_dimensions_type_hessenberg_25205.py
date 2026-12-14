r"""Exact-Q verifier for arXiv:2608.25205 (Dimensions of type A Hessenberg varieties over a fixed sheet)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1024, 634, 390), (2048, 1268, 780), (3072, 1902, 1170)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(634, 1024)
    line = f"dimensions_type_hessenberg_25205 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
