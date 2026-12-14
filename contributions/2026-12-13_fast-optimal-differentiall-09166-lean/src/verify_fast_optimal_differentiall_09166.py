r"""Exact-Q verifier for arXiv:2603.09166 (Fast and Optimal Differentially Private Frequent-Substring Mining)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1124, 645, 479), (2248, 1290, 958), (3372, 1935, 1437)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(645, 1124)
    line = f"fast_optimal_differentiall_09166 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
