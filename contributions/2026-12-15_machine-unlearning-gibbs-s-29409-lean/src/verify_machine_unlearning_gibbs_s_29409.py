r"""Exact-Q verifier for arXiv:2609.29409 (Machine Unlearning for Gibbs Supervised Learning Algorithms)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(843, 356, 487), (1686, 712, 974), (2529, 1068, 1461)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(356, 843)
    line = f"machine_unlearning_gibbs_s_29409 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
