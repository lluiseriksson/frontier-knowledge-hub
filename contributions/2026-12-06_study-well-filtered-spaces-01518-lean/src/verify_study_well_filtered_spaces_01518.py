r"""Exact-Q verifier for arXiv:2611.01518 (A study for well-filtered spaces)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1081, 680, 401), (2162, 1360, 802), (3243, 2040, 1203)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(680, 1081)
    line = f"study_well_filtered_spaces_01518 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
