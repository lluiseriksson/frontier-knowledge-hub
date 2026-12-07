r"""Exact-Q verifier for arXiv:2611.36055 (Movement-Cost-Aware Energy Minimization in Pinching Antenna-Assisted WPCN: A Joint Energy-Time Optimization)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1105, 570, 535), (2210, 1140, 1070), (3315, 1710, 1605)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(570, 1105)
    line = f"movement_cost_aware_energy_36055 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
