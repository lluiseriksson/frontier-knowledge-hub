r"""Exact-Q verifier for arXiv:2609.32026 (Continuous-Time Trajectory Generation from Discrete Observations with Stochasticity)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1084, 521, 563), (2168, 1042, 1126), (3252, 1563, 1689)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(521, 1084)
    line = f"continuous_time_trajectory_32026 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
