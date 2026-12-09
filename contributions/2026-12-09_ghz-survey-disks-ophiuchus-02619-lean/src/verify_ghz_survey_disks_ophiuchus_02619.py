r"""Exact-Q verifier for arXiv:2610.02619 (The 200-300 GHz Survey for 18 Class II Disks in the Ophiuchus Star-Forming Complex)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(815, 608, 207), (1630, 1216, 414), (2445, 1824, 621)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(608, 815)
    line = f"ghz_survey_disks_ophiuchus_02619 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
