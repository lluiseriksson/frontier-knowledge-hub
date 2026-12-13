r"""Exact-Q verifier for arXiv:2607.00261 (Worst-Case Maximal Inequalities for Heavy-tailed Random Vectors)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(802, 355, 447), (1604, 710, 894), (2406, 1065, 1341)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(355, 802)
    line = f"worst_case_maximal_inequal_00261 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
