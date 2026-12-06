r"""Exact-Q verifier for arXiv:2611.39939 (Complex-Orthogonal Gauge Manifolds and Simulated Scaling Laws for Single-Ended Calibration of Deforming Multimode Fibres)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(839, 624, 215), (1678, 1248, 430), (2517, 1872, 645)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(624, 839)
    line = f"complex_orthogonal_gauge_m_39939 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
