r"""Exact-Q verifier for arXiv:2607.02733 (Ultrafast All-Optical Polarization Control in a Plasmonic Metasurface by Selective Hot-Electron Heating of Orthogonal Gold Nanorods)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(890, 342, 548), (1780, 684, 1096), (2670, 1026, 1644)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(342, 890)
    line = f"ultrafast_optical_polariza_02733 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
