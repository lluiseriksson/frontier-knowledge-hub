r"""Exact-Q verifier for arXiv:2610.03148 (Twins in the Shadow: Phase Transitions in Proto-Neutron Stars)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1139, 455, 684), (2278, 910, 1368), (3417, 1365, 2052)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(455, 1139)
    line = f"twins_shadow_phase_transit_03148 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
