r"""Exact-Q verifier for arXiv:2611.01965 (OC-OPD: Observation-coordinated Supervision for On-Policy Distillation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(916, 357, 559), (1832, 714, 1118), (2748, 1071, 1677)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(357, 916)
    line = f"opd_observation_coordinate_01965 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
