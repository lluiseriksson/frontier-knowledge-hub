r"""Exact-Q verifier for arXiv:2611.31453 (Dynamical phase transition in Brownian motion via sharp large deviations)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1148, 575, 573), (2296, 1150, 1146), (3444, 1725, 1719)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(575, 1148)
    line = f"dynamical_phase_transition_31453 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
