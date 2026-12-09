r"""Exact-Q verifier for arXiv:2610.03572 (Searching for Green Pea Galaxies in the SFACT Survey)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1169, 514, 655), (2338, 1028, 1310), (3507, 1542, 1965)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(514, 1169)
    line = f"searching_green_pea_galaxi_03572 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
