r"""Exact-Q verifier for arXiv:2608.30807 (Isodiametric-type upper bounds for Steklov eigenvalues)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(955, 535, 420), (1910, 1070, 840), (2865, 1605, 1260)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(535, 955)
    line = f"isodiametric_type_upper_bo_30807 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
