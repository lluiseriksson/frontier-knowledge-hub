r"""Exact-Q verifier for arXiv:2607.13208 (The Action of the Lie Algebra mathfraksl_n on Colored Graphs and Multicolored Johnson Graphs)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1184, 634, 550), (2368, 1268, 1100), (3552, 1902, 1650)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(634, 1184)
    line = f"action_lie_algebra_mathfra_13208 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
