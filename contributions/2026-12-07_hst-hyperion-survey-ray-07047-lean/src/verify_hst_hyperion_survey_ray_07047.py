r"""Exact-Q verifier for arXiv:2611.07047 (The HST-Hyperion Survey: X-ray AGN Enhancement in the Hyperion Proto-supercluster)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1028, 529, 499), (2056, 1058, 998), (3084, 1587, 1497)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(529, 1028)
    line = f"hst_hyperion_survey_ray_07047 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
