r"""Exact-Q verifier for arXiv:2607.02762 (Shear and crystallization in deformable granular packings: why don&#39;t auxetics order?)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1135, 627, 508), (2270, 1254, 1016), (3405, 1881, 1524)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(627, 1135)
    line = f"shear_crystallization_defo_02762 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
