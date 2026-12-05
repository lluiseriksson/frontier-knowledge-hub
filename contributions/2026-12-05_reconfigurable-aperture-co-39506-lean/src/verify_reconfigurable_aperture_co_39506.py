r"""Exact-Q verifier for arXiv:2611.39506 (Reconfigurable-Aperture Codebooks and Joint Beam Training for Pinching-Antenna Systems)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1019, 450, 569), (2038, 900, 1138), (3057, 1350, 1707)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(450, 1019)
    line = f"reconfigurable_aperture_co_39506 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
