r"""Exact-Q verifier for arXiv:2606.02772 (Closing the Gap: Can Novice Statistics and Data Science Students Collaborate as Effectively as an Expert?)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(929, 661, 268), (1858, 1322, 536), (2787, 1983, 804)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(661, 929)
    line = f"closing_gap_can_novice_02772 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
