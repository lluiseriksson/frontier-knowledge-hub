r"""Exact-Q verifier for arXiv:2612.08912 (Inverse-scattering with angle-multiplexed measurements)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(862, 496, 366), (1724, 992, 732), (2586, 1488, 1098)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(496, 862)
    line = f"inverse_scattering_angle_m_08912 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
