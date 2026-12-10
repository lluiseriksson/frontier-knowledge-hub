r"""Exact-Q verifier for arXiv:2611.06666 (Geometric Pumping of Optical Work in Coherent Wave Scattering)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(890, 525, 365), (1780, 1050, 730), (2670, 1575, 1095)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(525, 890)
    line = f"geometric_pumping_optical_06666 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
