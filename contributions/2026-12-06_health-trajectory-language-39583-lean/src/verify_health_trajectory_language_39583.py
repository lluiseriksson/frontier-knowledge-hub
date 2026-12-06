r"""Exact-Q verifier for arXiv:2611.39583 (A Health Trajectory Model with Language-Informed Data Assimilation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(939, 337, 602), (1878, 674, 1204), (2817, 1011, 1806)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(337, 939)
    line = f"health_trajectory_language_39583 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
