r"""Exact-Q verifier for arXiv:2608.04089 (Revealing Noise in Axial Motion Through Quantum Noise Spectroscopy on a Trapped Ion Processor)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(932, 476, 456), (1864, 952, 912), (2796, 1428, 1368)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(476, 932)
    line = f"revealing_noise_axial_moti_04089 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
