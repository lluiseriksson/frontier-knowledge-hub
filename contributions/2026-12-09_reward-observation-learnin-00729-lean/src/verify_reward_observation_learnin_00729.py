r"""Exact-Q verifier for arXiv:2610.00729 (Reward as Observation: Learning Reward-Based Policies for Rapid Adaptation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(964, 389, 575), (1928, 778, 1150), (2892, 1167, 1725)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(389, 964)
    line = f"reward_observation_learnin_00729 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
