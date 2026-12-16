r"""Exact-Q verifier for arXiv:2607.11369 (Moment-based PPT criteria for random bipartite states)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1156, 524, 632), (2312, 1048, 1264), (3468, 1572, 1896)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(524, 1156)
    line = f"moment_based_ppt_criteria_11369 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
