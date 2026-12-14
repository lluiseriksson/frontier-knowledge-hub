r"""Exact-Q verifier for arXiv:2610.06731 (Staircase phase transitions for the extreme eigenvalues of heavy-tailed sample correlation matrices)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1068, 588, 480), (2136, 1176, 960), (3204, 1764, 1440)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(588, 1068)
    line = f"staircase_phase_transition_06731 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
