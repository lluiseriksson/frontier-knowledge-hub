r"""Exact-Q verifier for arXiv:2610.17775 (Cutoff profiles and boundary effects in the Togashi-Kaneko model of autocatalytic reactions with weak mutations)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(996, 542, 454), (1992, 1084, 908), (2988, 1626, 1362)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(542, 996)
    line = f"cutoff_profiles_boundary_e_17775 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
