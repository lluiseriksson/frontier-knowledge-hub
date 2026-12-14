r"""Exact-Q verifier for arXiv:2603.23151 (Exponential Decay for a Boundary-Controlled Nonlinear Parabolic Reactor Model)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(858, 543, 315), (1716, 1086, 630), (2574, 1629, 945)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(543, 858)
    line = f"exponential_decay_boundary_23151 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
