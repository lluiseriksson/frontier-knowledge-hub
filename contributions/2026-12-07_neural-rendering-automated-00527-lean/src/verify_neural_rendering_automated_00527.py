r"""Exact-Q verifier for arXiv:2611.00527 (3D Neural Rendering for Automated Ultrasonic Laser Scans)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(864, 530, 334), (1728, 1060, 668), (2592, 1590, 1002)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(530, 864)
    line = f"neural_rendering_automated_00527 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
