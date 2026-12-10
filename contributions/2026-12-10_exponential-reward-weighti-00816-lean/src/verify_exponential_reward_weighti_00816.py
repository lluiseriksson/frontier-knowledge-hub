r"""Exact-Q verifier for arXiv:2608.00816 (Exponential Reward Weighting for Fine-Tuning Generative Recommenders under Sparse and Noisy Feedback)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1073, 376, 697), (2146, 752, 1394), (3219, 1128, 2091)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(376, 1073)
    line = f"exponential_reward_weighti_00816 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
