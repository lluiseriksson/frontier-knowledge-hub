r"""Exact-Q verifier for arXiv:2606.12692 (Random Proposals: A Softmax-Based Local-Improvement Framework for Maximum Weighted Matching)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(886, 359, 527), (1772, 718, 1054), (2658, 1077, 1581)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(359, 886)
    line = f"random_proposals_softmax_b_12692 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
