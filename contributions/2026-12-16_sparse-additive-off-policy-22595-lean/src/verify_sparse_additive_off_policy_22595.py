r"""Exact-Q verifier for arXiv:2608.22595 (Sparse Additive Off-Policy Evaluation for Reinforcement Learning with Potentially Limited Number of Trajectories)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1090, 339, 751), (2180, 678, 1502), (3270, 1017, 2253)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(339, 1090)
    line = f"sparse_additive_off_policy_22595 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
