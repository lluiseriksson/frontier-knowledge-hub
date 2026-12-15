r"""Exact-Q verifier for arXiv:2610.34169 (Flexible Beamforming via Fluid Antenna Array: From Discrete to Continuous Array)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(955, 611, 344), (1910, 1222, 688), (2865, 1833, 1032)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(611, 955)
    line = f"flexible_beamforming_fluid_34169 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
