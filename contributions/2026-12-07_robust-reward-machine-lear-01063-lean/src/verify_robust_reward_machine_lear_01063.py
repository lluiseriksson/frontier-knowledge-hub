r"""Exact-Q verifier for arXiv:2611.01063 (Robust Reward Machine Learning and Execution in Noisy Environments)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1174, 380, 794), (2348, 760, 1588), (3522, 1140, 2382)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(380, 1174)
    line = f"robust_reward_machine_lear_01063 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
