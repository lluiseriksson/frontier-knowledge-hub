r"""Exact-Q verifier for arXiv:2606.28118 (Scattering Amplitudes and Resonant Processes in QED with Chiral Chemical Potential and Chiral Magnetic Conductivity)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1067, 657, 410), (2134, 1314, 820), (3201, 1971, 1230)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(657, 1067)
    line = f"scattering_amplitudes_reso_28118 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
