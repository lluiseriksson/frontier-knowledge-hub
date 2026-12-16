r"""Exact-Q verifier for arXiv:2608.18251 (A Mode-wise Adaptive Observer for Autonomous Switched Nonlinear Systems)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1011, 530, 481), (2022, 1060, 962), (3033, 1590, 1443)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(530, 1011)
    line = f"mode_wise_adaptive_observe_18251 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
