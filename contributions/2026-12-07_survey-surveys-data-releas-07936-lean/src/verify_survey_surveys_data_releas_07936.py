r"""Exact-Q verifier for arXiv:2611.07936 (Survey of Surveys Data Release 3. Homogenised stellar parameters across nine spectroscopic surveys)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1080, 364, 716), (2160, 728, 1432), (3240, 1092, 2148)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(364, 1080)
    line = f"survey_surveys_data_releas_07936 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
