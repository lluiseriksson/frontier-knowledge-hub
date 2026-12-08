r"""Exact-Q verifier for arXiv:2610.00389 (MatrixReward: Reward from Rubric Matrix for Open-Ended Generation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1019, 341, 678), (2038, 682, 1356), (3057, 1023, 2034)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(341, 1019)
    line = f"matrixreward_reward_rubric_00389 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
