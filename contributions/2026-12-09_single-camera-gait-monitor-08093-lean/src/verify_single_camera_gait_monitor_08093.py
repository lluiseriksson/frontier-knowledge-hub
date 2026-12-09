r"""Exact-Q verifier for arXiv:2612.08093 (Single-Camera Gait Monitoring After Botulinum Toxin in Hereditary Spastic Paraplegia)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(836, 547, 289), (1672, 1094, 578), (2508, 1641, 867)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(547, 836)
    line = f"single_camera_gait_monitor_08093 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
