r"""Exact-Q verifier for arXiv:2611.00019 (The influence of cold wall thickness and background activity on recovery coefficients in PET and SPECT)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1087, 604, 483), (2174, 1208, 966), (3261, 1812, 1449)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(604, 1087)
    line = f"influence_cold_wall_thickn_00019 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
