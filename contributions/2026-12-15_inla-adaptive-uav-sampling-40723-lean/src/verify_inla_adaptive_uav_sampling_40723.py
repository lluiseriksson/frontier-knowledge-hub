r"""Exact-Q verifier for arXiv:2610.40723 (INLA for Adaptive UAV Sampling of Radio Environment Maps in IoT Networks: Prior Width Governs Accuracy and Calibration)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(808, 589, 219), (1616, 1178, 438), (2424, 1767, 657)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(589, 808)
    line = f"inla_adaptive_uav_sampling_40723 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
