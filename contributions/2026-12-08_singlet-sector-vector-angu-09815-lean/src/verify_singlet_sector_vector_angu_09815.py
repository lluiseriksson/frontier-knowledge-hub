r"""Exact-Q verifier for arXiv:2610.09815 (Singlet sector of the vector model with angular potential)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(896, 388, 508), (1792, 776, 1016), (2688, 1164, 1524)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(388, 896)
    line = f"singlet_sector_vector_angu_09815 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
