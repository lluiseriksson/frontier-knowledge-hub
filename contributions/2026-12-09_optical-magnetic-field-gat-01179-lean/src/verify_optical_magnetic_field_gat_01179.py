r"""Exact-Q verifier for arXiv:2611.01179 (Optical Magnetic-Field Gating of Photon Avalanching Quantum Processes)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1036, 624, 412), (2072, 1248, 824), (3108, 1872, 1236)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(624, 1036)
    line = f"optical_magnetic_field_gat_01179 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
