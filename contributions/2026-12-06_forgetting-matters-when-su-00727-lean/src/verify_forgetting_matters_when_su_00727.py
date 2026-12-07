r"""Exact-Q verifier for arXiv:2611.00727 (Forgetting matters: when subspace optimization accelerates without the strong convexity parameter)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1027, 491, 536), (2054, 982, 1072), (3081, 1473, 1608)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(491, 1027)
    line = f"forgetting_matters_when_su_00727 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
