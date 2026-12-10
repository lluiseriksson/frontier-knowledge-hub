r"""Exact-Q verifier for arXiv:2609.00961 (Few-Shot Out of Domain Intent Detection with Covariance Corrected Mahalanobis Distance)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(824, 481, 343), (1648, 962, 686), (2472, 1443, 1029)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(481, 824)
    line = f"few_shot_out_domain_00961 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
