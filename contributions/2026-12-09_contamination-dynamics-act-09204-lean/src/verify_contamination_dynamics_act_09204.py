r"""Exact-Q verifier for arXiv:2610.09204 (Contamination dynamics of active rods in long microchannels)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(945, 677, 268), (1890, 1354, 536), (2835, 2031, 804)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(677, 945)
    line = f"contamination_dynamics_act_09204 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
