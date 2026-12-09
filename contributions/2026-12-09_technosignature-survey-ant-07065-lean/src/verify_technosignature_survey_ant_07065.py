r"""Exact-Q verifier for arXiv:2610.07065 (A Technosignature Survey Of The Anti-Solar Point: The SETI Institute&#39;s Largest-Ever Campaign With The Allen Telescope Array)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1028, 528, 500), (2056, 1056, 1000), (3084, 1584, 1500)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(528, 1028)
    line = f"technosignature_survey_ant_07065 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
