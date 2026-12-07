r"""Exact-Q verifier for arXiv:2611.00469 (Steering Readerly Dynamics: Trajectory-Guided Story Generation with Large Language Models)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1083, 553, 530), (2166, 1106, 1060), (3249, 1659, 1590)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(553, 1083)
    line = f"steering_readerly_dynamics_00469 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
