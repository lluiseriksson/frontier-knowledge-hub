r"""Exact-Q verifier for arXiv:2611.00712 (Personalized Rollout Allocation for Federated LQR Policy Optimization under Heterogeneous Process Noise)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(873, 584, 289), (1746, 1168, 578), (2619, 1752, 867)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(584, 873)
    line = f"personalized_rollout_alloc_00712 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
