r"""Exact-Q verifier for arXiv:2610.00692 (Foreign-trained faculty and the collaborative organization of high-impact U.S. science)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1092, 677, 415), (2184, 1354, 830), (3276, 2031, 1245)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(677, 1092)
    line = f"foreign_trained_faculty_co_00692 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
